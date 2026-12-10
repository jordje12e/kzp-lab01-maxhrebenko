package ua.lpnu.kzp;

/**
 * Повідомляє, що операція збереження, експорту чи відновлення даних не
 * завершилася звичайним результатом (лабораторна робота № 5).
 *
 * <p>Зберігає першопричину через {@code cause}: вихідну {@link
 * java.io.IOException}, {@link NumberFormatException} чи помилку рефлексії
 * не приховано, а передано далі з контекстом.</p>
 */
public class DataStorageException extends Exception {

    private static final long serialVersionUID = 1L;

    /** Створює виняток із повідомленням. */
    public DataStorageException(String message) {
        super(message);
    }

    /** Створює виняток із повідомленням і першопричиною. */
    public DataStorageException(String message, Throwable cause) {
        super(message, cause);
    }
}
