package ua.lpnu.kzp;

import java.io.IOException;
import java.io.PrintStream;
import java.io.UncheckedIOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.DoubleSummaryStatistics;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Locale;
import java.util.Map;
import java.util.Optional;

/**
 * Консольна програма обробки товарів магазину техніки (варіант 10).
 *
 * <p>Лабораторна робота № 5: товари тепер зберігаються у параметризованому
 * {@link Repository}, а не напряму у списку. Після побудови текстового
 * звіту програма експортує сховище у CSV через рефлексивний {@link
 * CsvExporter}, читає CSV назад через {@link CsvParser} і {@link
 * ProductParser#fromFields}, і звіряє відновлені товари з початковими
 * (round-trip).</p>
 */
public final class Main {

    private static final Path DEFAULT_INPUT = Path.of("data", "input.csv");
    private static final Path DEFAULT_OUTPUT = Path.of("out", "report.txt");
    private static final String SAMPLE_NAME = "Lenovo IdeaPad 3";

    private Main() {
    }

    public static void main(String[] args) {
        System.setOut(new PrintStream(System.out, true, StandardCharsets.UTF_8));

        if (containsFlag(args, "--help")) {
            printUsage();
            return;
        }
        if (containsFlag(args, "--version")) {
            System.out.println(VersionInfo.current());
            return;
        }

        Path input = argumentValue(args, "--input").map(Path::of).orElse(DEFAULT_INPUT);
        Path output = argumentValue(args, "--output").map(Path::of).orElse(DEFAULT_OUTPUT);

        List<String> lines;
        try {
            lines = Files.readAllLines(input, StandardCharsets.UTF_8);
        } catch (IOException exception) {
            System.out.printf("Не вдалося прочитати файл %s: %s%n", input, exception.getMessage());
            return;
        }

        String report = buildReport(lines);
        System.out.print(report);
        writeReport(output, report);

        Path csvPath = output.resolveSibling("products.csv");
        runPersistenceDemo(lines, csvPath);
    }

    /**
     * Розбирає всі рядки у товари, збирає помилки й формує текст звіту,
     * використовуючи Stream API для підсумків і вибірок.
     *
     * @param lines рядки вхідного CSV-файлу
     * @return готовий, відформатований текст звіту
     */
    static String buildReport(List<String> lines) {
        ParseResult parsed = parseProducts(lines);

        StringBuilder report = new StringBuilder();
        appendBaseMetrics(report, parsed.products(), parsed.errors());
        appendStreamQueries(report, parsed.products());
        return report.toString();
    }

    /** Розбирає рядки у товари, збираючи помилки замість переривання обробки. */
    private static ParseResult parseProducts(List<String> lines) {
        List<Product> products = new ArrayList<>();
        List<String> errors = new ArrayList<>();

        for (int lineNumber = 1; lineNumber <= lines.size(); lineNumber++) {
            String line = lines.get(lineNumber - 1);
            try {
                products.add(ProductParser.fromCsv(line));
            } catch (IllegalArgumentException exception) {
                errors.add("Рядок %d: %s".formatted(lineNumber, exception.getMessage()));
            }
        }
        return new ParseResult(products, errors);
    }

    /**
     * Будує сховище товарів, експортує його у CSV, читає назад і звіряє
     * результат round-trip перевіркою. Усі помилки збереження повідомляються
     * користувачу, а не приховуються порожнім catch.
     */
    private static void runPersistenceDemo(List<String> lines, Path csvPath) {
        Repository<Product> repository = new Repository<>();
        parseProducts(lines).products().forEach(repository::add);

        try {
            CsvExporter.write(csvPath, Product.class, repository.all());

            String csvText = Files.readString(csvPath, StandardCharsets.UTF_8);
            List<Product> restored = restoreFromCsv(csvText);
            boolean roundTripOk = repository.all().equals(restored);

            System.out.printf("Товарів у сховищі: %d%n", repository.size());
            System.out.printf("CSV експортовано: %s%n", csvPath);
            System.out.printf("Round-trip успішний: %b%n", roundTripOk);
        } catch (IOException | DataStorageException exception) {
            System.out.printf("Не вдалося виконати CSV-експорт/імпорт: %s%n", exception.getMessage());
        }
    }

    /** Читає CSV назад через {@link CsvParser} і відновлює товари за заголовком. */
    private static List<Product> restoreFromCsv(String csvText) throws DataStorageException {
        List<List<String>> rows = CsvParser.parseDocument(csvText);
        List<Product> restored = new ArrayList<>();
        if (rows.isEmpty()) {
            return restored;
        }

        List<String> header = rows.get(0);
        for (int rowIndex = 1; rowIndex < rows.size(); rowIndex++) {
            List<String> row = rows.get(rowIndex);
            Map<String, String> fields = new LinkedHashMap<>();
            for (int column = 0; column < header.size() && column < row.size(); column++) {
                fields.put(header.get(column), row.get(column));
            }
            restored.add(ProductParser.fromFields(fields));
        }
        return restored;
    }

    private static void appendBaseMetrics(StringBuilder report, List<Product> products, List<String> errors) {
        int validCount = products.size();
        double averagePrice = products.stream().mapToDouble(Product::price).average().orElse(0.0);
        int maxWarranty = products.stream().mapToInt(Product::warrantyMonths).max().orElse(0);
        int totalStock = products.stream().mapToInt(Product::stock).sum();
        double totalWarrantyCost = products.stream().mapToDouble(Product::warrantyCost).sum();

        report.append(line("Коректних записів: %d", validCount));
        report.append(line("Середня ціна: %.2f грн", averagePrice));
        report.append(line("Найдовша гарантія: %d міс", maxWarranty));
        report.append(line("Загальна кількість на складі: %d шт", totalStock));
        report.append(line("Загальна вартість гарантійного обслуговування: %.2f грн", totalWarrantyCost));
        report.append(line("Помилок: %d", errors.size()));
        for (String error : errors) {
            report.append(error).append(System.lineSeparator());
        }
    }

    private static void appendStreamQueries(StringBuilder report, List<Product> products) {
        List<Product> inStock = ProductQueries.withPositiveStock(products);
        report.append(line("Товарів у наявності: %d", inStock.size()));

        List<String> sortedNames = ProductQueries.names(products);
        report.append(line("Назви (відсортовано): %s", String.join(", ", sortedNames)));

        Map<ProductKind, Double> stockValueByCategory = ProductQueries.stockValueByCategory(products);
        for (ProductKind kind : ProductKind.values()) {
            report.append(line("Вартість залишку [%s]: %.2f грн",
                    kind.label(), stockValueByCategory.getOrDefault(kind, 0.0)));
        }

        DoubleSummaryStatistics priceStats = ProductQueries.priceStatistics(products);
        report.append(line("Ціна: мін=%.2f, макс=%.2f грн", priceStats.getMin(), priceStats.getMax()));

        List<String> top = ProductQueries.topByPriceDescending(products, 3);
        report.append(line("Топ-3 за ціною: %s", String.join(", ", top)));

        Optional<Product> found = ProductQueries.findByName(products, SAMPLE_NAME);
        report.append(line("Знайдено '%s': %b", SAMPLE_NAME, found.isPresent()));
    }

    private static String line(String pattern, Object... args) {
        return String.format(Locale.ROOT, pattern, args) + System.lineSeparator();
    }

    private static void writeReport(Path output, String report) {
        Path parent = output.toAbsolutePath().getParent();
        try {
            if (parent != null) {
                Files.createDirectories(parent);
            }
            Files.writeString(output, report, StandardCharsets.UTF_8);
        } catch (IOException exception) {
            throw new UncheckedIOException("Не вдалося записати звіт у " + output, exception);
        }
    }

    private static void printUsage() {
        System.out.printf("Використання: java -jar lab05.jar [--help] [--version] "
                + "[--input <файл>] [--output <файл>]%n");
    }

    private static boolean containsFlag(String[] args, String flag) {
        for (String arg : args) {
            if (flag.equals(arg)) {
                return true;
            }
        }
        return false;
    }

    private static Optional<String> argumentValue(String[] args, String name) {
        for (int i = 0; i < args.length - 1; i++) {
            if (name.equals(args[i])) {
                return Optional.of(args[i + 1]);
            }
        }
        return Optional.empty();
    }

    /** Проміжний результат розбору вхідного CSV: коректні товари й повідомлення про помилки. */
    private record ParseResult(List<Product> products, List<String> errors) {
    }
}
