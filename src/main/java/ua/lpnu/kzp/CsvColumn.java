package ua.lpnu.kzp;

import java.lang.annotation.ElementType;
import java.lang.annotation.Retention;
import java.lang.annotation.RetentionPolicy;
import java.lang.annotation.Target;

/**
 * Позначає поле класу як стовпець CSV-експорту (лабораторна робота № 5).
 *
 * <p>Анотація доступна під час виконання ({@link RetentionPolicy#RUNTIME}),
 * тому {@link CsvExporter} може прочитати її рефлексією, і застосовується
 * лише до полів ({@link ElementType#FIELD}). Сама анотація не змінює
 * поведінку поля й не виконує експорт - вона лише описує контракт, який
 * використовує експортер.</p>
 */
@Retention(RetentionPolicy.RUNTIME)
@Target(ElementType.FIELD)
public @interface CsvColumn {

    /** Повертає заголовок CSV-стовпця для цього поля. */
    String value();
}
