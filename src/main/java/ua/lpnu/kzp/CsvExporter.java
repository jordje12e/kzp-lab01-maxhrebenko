package ua.lpnu.kzp;

import java.io.IOException;
import java.lang.reflect.Field;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.Comparator;
import java.util.List;

/**
 * Універсальний рефлексивний CSV-експортер (лабораторна робота № 5).
 *
 * <p>Не містить назв класів чи підтипів конкретного домену: параметрами є
 * клас записів і список екземплярів. Експортер лише читає поля, позначені
 * {@link CsvColumn}, і не викликає гетери конкретного домену. У разі
 * успадкування проходить ланцюжок класів до {@link Object}, щоб знайти й
 * успадковані анотовані поля (вони приватні в базовому класі).</p>
 */
public final class CsvExporter {

    private CsvExporter() {
    }

    /**
     * Записує анотовані поля об'єктів у CSV-файл через {@link Path} і
     * {@link Files} з явним UTF-8.
     *
     * @param <T>     тип записів
     * @param path    шлях до CSV-файлу
     * @param type    клас записів (передається окремо, щоб заголовок існував
     *                навіть для порожнього списку)
     * @param records записи для експорту
     * @throws DataStorageException якщо клас не має жодного анотованого поля,
     *                              поля неможливо прочитати рефлексією або
     *                              файл неможливо записати
     */
    public static <T> void write(Path path, Class<T> type, List<? extends T> records)
            throws DataStorageException {
        List<Field> fields = annotatedFields(type);
        if (fields.isEmpty()) {
            throw new DataStorageException(
                    "Клас %s не має жодного поля, анотованого @CsvColumn".formatted(type.getName()));
        }

        StringBuilder csv = new StringBuilder();
        List<String> header = new ArrayList<>();
        for (Field field : fields) {
            header.add(escape(field.getAnnotation(CsvColumn.class).value()));
        }
        csv.append(String.join(",", header)).append(System.lineSeparator());

        for (T record : records) {
            csv.append(buildRow(fields, record)).append(System.lineSeparator());
        }

        Path parent = path.toAbsolutePath().getParent();
        try {
            if (parent != null) {
                Files.createDirectories(parent);
            }
            Files.writeString(path, csv.toString(), StandardCharsets.UTF_8);
        } catch (IOException exception) {
            throw new DataStorageException("Не вдалося записати CSV у " + path, exception);
        }
    }

    private static <T> String buildRow(List<Field> fields, T record) throws DataStorageException {
        List<String> values = new ArrayList<>(fields.size());
        for (Field field : fields) {
            field.trySetAccessible();
            Object value;
            try {
                value = field.get(record);
            } catch (IllegalAccessException exception) {
                throw new DataStorageException("Немає доступу до поля " + field.getName(), exception);
            }
            values.add(escape(String.valueOf(value)));
        }
        return String.join(",", values);
    }

    /** Збирає анотовані поля класу й усіх його предків аж до {@code Object}, відсортовані за іменем. */
    private static List<Field> annotatedFields(Class<?> type) {
        List<Field> fields = new ArrayList<>();
        for (Class<?> current = type; current != null && current != Object.class;
                current = current.getSuperclass()) {
            Arrays.stream(current.getDeclaredFields())
                    .filter(field -> field.isAnnotationPresent(CsvColumn.class))
                    .forEach(fields::add);
        }
        fields.sort(Comparator.comparing(Field::getName));
        return fields;
    }

    /** Екранує кому, лапку й перенесення рядка за правилами CSV. */
    static String escape(String value) {
        boolean needsQuoting = value.indexOf(',') >= 0
                || value.indexOf('"') >= 0
                || value.indexOf('\n') >= 0
                || value.indexOf('\r') >= 0;
        if (!needsQuoting) {
            return value;
        }
        return "\"" + value.replace("\"", "\"\"") + "\"";
    }
}
