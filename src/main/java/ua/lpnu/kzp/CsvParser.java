package ua.lpnu.kzp;

import java.util.ArrayList;
import java.util.List;

/**
 * Читає CSV-документ машиною станів, яка розрізняє кому та перенесення
 * рядка всередині й поза лапками (лабораторна робота № 5).
 *
 * <p>Звичайний {@code split(",")} не є коректним CSV-парсером: він розділяє
 * поле всередині лапок. Цей парсер повертає список логічних записів,
 * а не список фізичних рядків файлу - один запис може займати кілька
 * фізичних рядків, якщо поле у лапках містить перенесення рядка.</p>
 */
public final class CsvParser {

    private CsvParser() {
    }

    /**
     * Розбирає весь текст CSV-документа на рядки записів.
     *
     * @param text повний текст CSV-файлу
     * @return список записів, кожен - список значень полів у початковому порядку
     */
    public static List<List<String>> parseDocument(String text) {
        List<List<String>> rows = new ArrayList<>();
        List<String> currentRow = new ArrayList<>();
        StringBuilder field = new StringBuilder();
        boolean inQuotes = false;
        boolean rowStarted = false;

        int length = text.length();
        int i = 0;
        while (i < length) {
            char character = text.charAt(i);
            if (inQuotes) {
                if (character == '"') {
                    if (i + 1 < length && text.charAt(i + 1) == '"') {
                        field.append('"');
                        i++;
                    } else {
                        inQuotes = false;
                    }
                } else {
                    field.append(character);
                }
            } else {
                switch (character) {
                    case '"' -> inQuotes = true;
                    case ',' -> {
                        currentRow.add(field.toString());
                        field.setLength(0);
                        rowStarted = true;
                    }
                    case '\r' -> {
                        // ігнорується; межу рядка визначає символ \n
                    }
                    case '\n' -> {
                        currentRow.add(field.toString());
                        field.setLength(0);
                        rows.add(currentRow);
                        currentRow = new ArrayList<>();
                        rowStarted = false;
                    }
                    default -> {
                        field.append(character);
                        rowStarted = true;
                    }
                }
            }
            i++;
        }

        if (rowStarted || field.length() > 0 || !currentRow.isEmpty()) {
            currentRow.add(field.toString());
            rows.add(currentRow);
        }
        return rows;
    }
}
