package ua.lpnu.kzp;

import org.junit.jupiter.api.Test;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertNull;
import static org.junit.jupiter.api.Assertions.assertSame;

class DataStorageExceptionTest {

    @Test
    void messageOnlyConstructorHasNoCause() {
        DataStorageException exception = new DataStorageException("помилка");

        assertEquals("помилка", exception.getMessage());
        assertNull(exception.getCause());
    }

    @Test
    void messageAndCauseConstructorKeepsCause() {
        RuntimeException cause = new RuntimeException("першопричина");
        DataStorageException exception = new DataStorageException("помилка", cause);

        assertEquals("помилка", exception.getMessage());
        assertSame(cause, exception.getCause());
    }
}
