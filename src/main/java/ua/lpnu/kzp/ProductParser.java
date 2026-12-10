package ua.lpnu.kzp;

import java.util.Map;

/**
 * Розбирає товар із вхідних даних у об'єкт {@link Product}.
 *
 * <p>Лабораторна робота № 3: залежно від категорії створюється конкретний
 * підтип - {@link Laptop} або {@link Peripheral}. Формат рядка вхідного
 * CSV: {@code назва;категорія;ціна;гарантія(міс);залишок(шт)}.</p>
 *
 * <p>Лабораторна робота № 5: {@link #fromFields} відновлює товар із
 * CSV-рядка, прочитаного універсальним {@link CsvExporter}/{@link
 * CsvParser} (стовпці - за іменами з {@link CsvColumn}). Це предметна
 * логіка: вона знає назви стовпців і конкретні підтипи, на відміну від
 * самого експортера й парсера, які про домен нічого не знають.</p>
 */
public final class ProductParser {

    private static final int FIELD_COUNT = 5;

    private ProductParser() {
    }

    /**
     * Статичний фабричний метод: перетворює рядок вхідного CSV на товар.
     *
     * @param line один рядок вхідного файлу
     * @return готовий, перевірений об'єкт конкретного підтипу {@link Product}
     * @throws IllegalArgumentException якщо рядок має неправильний формат
     *                                  або якесь поле порушує обмеження
     */
    public static Product fromCsv(String line) {
        if (line == null || line.isBlank()) {
            throw new IllegalArgumentException("Порожній рядок");
        }

        String[] fields = line.split(";", -1);
        if (fields.length != FIELD_COUNT) {
            throw new IllegalArgumentException(
                    "Очікується %d полів, отримано %d".formatted(FIELD_COUNT, fields.length));
        }

        String name = fields[0].trim();
        ProductKind kind = ProductKind.fromLabel(fields[1].trim());

        double price;
        int warrantyMonths;
        int stock;
        try {
            price = Double.parseDouble(fields[2].trim());
            warrantyMonths = Integer.parseInt(fields[3].trim());
            stock = Integer.parseInt(fields[4].trim());
        } catch (NumberFormatException exception) {
            throw new IllegalArgumentException("Числове поле має помилковий формат", exception);
        }

        return switch (kind) {
            case LAPTOP -> new Laptop(name, price, warrantyMonths, stock);
            case PERIPHERAL -> new Peripheral(name, price, warrantyMonths, stock);
        };
    }

    /**
     * Відновлює товар зі стовпців CSV, прочитаних {@link CsvParser} і
     * зіставлених із заголовком (ключі - назви стовпців {@link CsvColumn}).
     *
     * @param fields стовпець CSV -> значення для одного рядка даних
     * @return відновлений об'єкт конкретного підтипу {@link Product}
     * @throws DataStorageException якщо відсутній потрібний стовпець,
     *                              категорія невідома або число має хибний формат
     */
    public static Product fromFields(Map<String, String> fields) throws DataStorageException {
        String name = requireColumn(fields, "Назва");
        String kindLabel = requireColumn(fields, "Категорія");
        String priceText = requireColumn(fields, "Ціна");
        String warrantyText = requireColumn(fields, "Гарантія");
        String stockText = requireColumn(fields, "Залишок");

        try {
            ProductKind kind = ProductKind.valueOf(kindLabel);
            double price = Double.parseDouble(priceText);
            int warrantyMonths = Integer.parseInt(warrantyText);
            int stock = Integer.parseInt(stockText);

            return switch (kind) {
                case LAPTOP -> new Laptop(name, price, warrantyMonths, stock);
                case PERIPHERAL -> new Peripheral(name, price, warrantyMonths, stock);
            };
        } catch (IllegalArgumentException exception) {
            // NumberFormatException є підтипом IllegalArgumentException, тому окремий
            // catch для неї був би недосяжним (multi-catch це забороняє компілятор).
            throw new DataStorageException(
                    "Не вдалося відновити товар '%s' із CSV: %s".formatted(name, exception.getMessage()),
                    exception);
        }
    }

    private static String requireColumn(Map<String, String> fields, String column) throws DataStorageException {
        String value = fields.get(column);
        if (value == null) {
            throw new DataStorageException("У CSV-рядку відсутній стовпець: " + column);
        }
        return value;
    }
}
