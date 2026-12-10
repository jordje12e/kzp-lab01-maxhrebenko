package ua.lpnu.kzp;

import java.util.ArrayList;
import java.util.List;
import java.util.Objects;
import java.util.function.Predicate;

/**
 * Типобезпечне параметризоване сховище об'єктів у пам'яті
 * (лабораторна робота № 5). Сховище не знає конкретного типу {@code T} -
 * параметр типу задається під час створення об'єкта і перевіряється
 * компілятором без сирих типів (raw types).
 *
 * @param <T> тип записів, які зберігає це сховище
 */
public final class Repository<T> {

    private final List<T> items = new ArrayList<>();

    /** Додає непорожній запис до сховища. */
    public void add(T item) {
        items.add(Objects.requireNonNull(item, "Запис не може бути null"));
    }

    /** Повертає незмінний знімок усіх записів: зовнішній код не змінює внутрішній список. */
    public List<T> all() {
        return List.copyOf(items);
    }

    /** Повертає записи, що задовольняють умову. {@code ? super T} приймає предикат для T або його супертипу. */
    public List<T> find(Predicate<? super T> condition) {
        return items.stream().filter(condition).toList();
    }

    /** Повертає кількість записів у сховищі. */
    public int size() {
        return items.size();
    }
}
