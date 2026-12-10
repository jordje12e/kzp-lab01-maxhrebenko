package ua.lpnu.kzp;

import org.junit.jupiter.api.Test;

import java.util.List;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertTrue;

class CsvParserTest {

    @Test
    void parsesSimpleTwoRowDocument() {
        List<List<String>> rows = CsvParser.parseDocument("Назва,Ціна\nМиша,500\n");

        assertEquals(2, rows.size());
        assertEquals(List.of("Назва", "Ціна"), rows.get(0));
        assertEquals(List.of("Миша", "500"), rows.get(1));
    }

    @Test
    void commaInsideQuotesDoesNotSplitField() {
        List<List<String>> rows = CsvParser.parseDocument("Назва,Опис\n\"Карти, що говорять\",1988\n");

        assertEquals("Карти, що говорять", rows.get(1).get(0));
        assertEquals("1988", rows.get(1).get(1));
    }

    @Test
    void doubledQuoteInsideQuotedFieldBecomesOneQuote() {
        List<List<String>> rows = CsvParser.parseDocument("Назва\n\"Товар \"\"Преміум\"\"\"\n");

        assertEquals("Товар \"Преміум\"", rows.get(1).get(0));
    }

    @Test
    void newlineInsideQuotedFieldStaysInsideOneLogicalRow() {
        List<List<String>> rows = CsvParser.parseDocument("Назва,Опис\n\"Рядок1\nРядок2\",ок\n");

        assertEquals(2, rows.size());
        assertTrue(rows.get(1).get(0).contains("\n"));
        assertEquals("ок", rows.get(1).get(1));
    }

    @Test
    void documentWithoutTrailingNewlineStillReturnsLastRow() {
        List<List<String>> rows = CsvParser.parseDocument("Назва,Ціна\nМиша,500");

        assertEquals(2, rows.size());
        assertEquals(List.of("Миша", "500"), rows.get(1));
    }

    @Test
    void emptyDocumentReturnsNoRows() {
        assertEquals(List.of(), CsvParser.parseDocument(""));
    }
}
