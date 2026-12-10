package ua.lpnu.kzp;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.io.TempDir;

import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.List;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;

class CsvExporterTest {

    /** Клас без жодного поля, анотованого {@link CsvColumn}. */
    private static final class Plain {
        private final String value;

        Plain(String value) {
            this.value = value;
        }
    }

    @Test
    void writesHeaderAndRowsForAnnotatedClass(@TempDir Path tempDir) throws Exception {
        Path csv = tempDir.resolve("products.csv");
        List<Product> products = List.of(new Laptop("Lenovo IdeaPad 3", 24999.0, 24, 5));

        CsvExporter.write(csv, Product.class, products);

        String text = Files.readString(csv, StandardCharsets.UTF_8);
        List<List<String>> rows = CsvParser.parseDocument(text);

        assertEquals(2, rows.size());
        assertTrue(rows.get(0).contains("Назва"));
        assertTrue(rows.get(1).contains("Lenovo IdeaPad 3"));
    }

    @Test
    void emptyListStillWritesHeaderOnly(@TempDir Path tempDir) throws Exception {
        Path csv = tempDir.resolve("empty.csv");

        CsvExporter.write(csv, Product.class, List.of());

        List<List<String>> rows = CsvParser.parseDocument(Files.readString(csv, StandardCharsets.UTF_8));
        assertEquals(1, rows.size());
    }

    @Test
    void classWithoutAnnotatedFieldsThrows(@TempDir Path tempDir) {
        Path csv = tempDir.resolve("plain.csv");

        assertThrows(DataStorageException.class,
                () -> CsvExporter.write(csv, Plain.class, List.of(new Plain("x"))));
    }

    @Test
    void commaAndQuoteInNameAreEscapedAndRoundTripCorrectly(@TempDir Path tempDir) throws Exception {
        Path csv = tempDir.resolve("escaped.csv");
        Product original = new Peripheral("Миша \"Турбо\", чорна", 500.0, 6, 3);

        CsvExporter.write(csv, Product.class, List.of(original));

        List<List<String>> rows = CsvParser.parseDocument(Files.readString(csv, StandardCharsets.UTF_8));
        List<String> header = rows.get(0);
        List<String> data = rows.get(1);
        int nameColumn = header.indexOf("Назва");

        assertEquals("Миша \"Турбо\", чорна", data.get(nameColumn));
    }

    @Test
    void fileSystemErrorIsWrappedAsDataStorageException(@TempDir Path tempDir) throws Exception {
        Path blockingFile = tempDir.resolve("not-a-directory");
        Files.writeString(blockingFile, "х");
        Path unwritable = blockingFile.resolve("products.csv");

        assertThrows(DataStorageException.class,
                () -> CsvExporter.write(unwritable, Product.class, List.of()));
    }
}
