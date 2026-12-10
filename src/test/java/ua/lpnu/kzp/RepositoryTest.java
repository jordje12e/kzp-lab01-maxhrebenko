package ua.lpnu.kzp;

import org.junit.jupiter.api.Test;

import java.util.List;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;

class RepositoryTest {

    @Test
    void allReturnsSnapshotThatDoesNotAffectRepository() {
        Repository<Product> repository = new Repository<>();
        repository.add(new Laptop("A", 1000.0, 12, 1));

        List<Product> snapshot = repository.all();
        assertThrows(UnsupportedOperationException.class, () -> snapshot.add(new Laptop("B", 1.0, 1, 1)));
        assertEquals(1, repository.size());
    }

    @Test
    void addRejectsNull() {
        Repository<Product> repository = new Repository<>();
        assertThrows(NullPointerException.class, () -> repository.add(null));
    }

    @Test
    void findReturnsOnlyMatchingRecords() {
        Repository<Product> repository = new Repository<>();
        repository.add(new Laptop("Ноутбук A", 1000.0, 12, 2));
        repository.add(new Peripheral("Миша", 500.0, 6, 0));

        List<Product> inStock = repository.find(product -> product.stock() > 0);

        assertEquals(1, inStock.size());
        assertTrue(inStock.get(0) instanceof Laptop);
    }

    @Test
    void emptyRepositoryHasZeroSize() {
        Repository<String> repository = new Repository<>();
        assertEquals(0, repository.size());
        assertEquals(List.of(), repository.all());
    }
}
