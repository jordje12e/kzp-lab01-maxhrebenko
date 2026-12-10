package ua.lpnu.kzp;

import org.junit.jupiter.api.Test;

import java.util.LinkedHashMap;
import java.util.Map;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;

class ProductParserFromFieldsTest {

    private static Map<String, String> validLaptopFields() {
        Map<String, String> fields = new LinkedHashMap<>();
        fields.put("Назва", "Lenovo IdeaPad 3");
        fields.put("Категорія", "LAPTOP");
        fields.put("Ціна", "24999.0");
        fields.put("Гарантія", "24");
        fields.put("Залишок", "5");
        return fields;
    }

    @Test
    void restoresLaptopFromValidFields() throws Exception {
        Product product = ProductParser.fromFields(validLaptopFields());

        assertTrue(product instanceof Laptop);
        assertEquals("Lenovo IdeaPad 3", product.name());
        assertEquals(24, product.warrantyMonths());
    }

    @Test
    void missingColumnThrowsDataStorageException() {
        Map<String, String> fields = validLaptopFields();
        fields.remove("Ціна");

        assertThrows(DataStorageException.class, () -> ProductParser.fromFields(fields));
    }

    @Test
    void invalidNumberThrowsDataStorageException() {
        Map<String, String> fields = validLaptopFields();
        fields.put("Ціна", "не число");

        assertThrows(DataStorageException.class, () -> ProductParser.fromFields(fields));
    }

    @Test
    void unknownCategoryThrowsDataStorageException() {
        Map<String, String> fields = validLaptopFields();
        fields.put("Категорія", "ТЕЛЕВІЗОР");

        assertThrows(DataStorageException.class, () -> ProductParser.fromFields(fields));
    }
}
