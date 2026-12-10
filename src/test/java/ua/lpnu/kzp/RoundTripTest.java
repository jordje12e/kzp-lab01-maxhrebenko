package ua.lpnu.kzp;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.io.TempDir;

import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;

import static org.junit.jupiter.api.Assertions.assertEquals;

/**
 * Перевіряє послідовність "об'єкт -> CSV -> об'єкт" (round-trip):
 * записані й відновлені товари мають бути рівними.
 */
class RoundTripTest {

    @Test
    void writingAndReadingBackReproducesOriginalProducts(@TempDir Path tempDir) throws Exception {
        List<Product> original = List.of(
                new Laptop("Lenovo IdeaPad 3", 24999.0, 24, 5),
                new Peripheral("Миша Logitech", 799.0, 12, 10));

        Path csv = tempDir.resolve("round-trip.csv");
        CsvExporter.write(csv, Product.class, original);

        List<Product> restored = readProducts(csv);

        assertEquals(original, restored);
    }

    @Test
    void emptyRepositoryRoundTripsToEmptyList(@TempDir Path tempDir) throws Exception {
        Path csv = tempDir.resolve("empty-round-trip.csv");
        CsvExporter.write(csv, Product.class, List.of());

        assertEquals(List.of(), readProducts(csv));
    }

    private static List<Product> readProducts(Path csv) throws Exception {
        String text = Files.readString(csv, StandardCharsets.UTF_8);
        List<List<String>> rows = CsvParser.parseDocument(text);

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
}
