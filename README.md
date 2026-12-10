# КЗП — Лабораторна робота № 5

Варіант 10, домен "Магазин техніки".

## Що нового порівняно з лабою 4

Застосунок більше не зберігає товари напряму у `List`, а описує власне
збереження даних у CSV через рефлексію:

- `Repository<T>` — типобезпечне параметризоване сховище товарів.
- `CsvColumn` — власна анотація (`@Retention(RUNTIME)`, `@Target(FIELD)`), що
  позначає поля `Product`, які потрапляють у CSV.
- `CsvExporter` — універсальний рефлексивний експортер: не знає про
  `Product`, `Laptop` чи `Peripheral`, працює з будь-яким класом, поля якого
  позначені `@CsvColumn` (проходить ланцюжок класів до `Object`, щоб знайти
  успадковані поля).
- `CsvParser` — читає CSV-документ машиною станів (а не `split(",")`),
  коректно обробляючи поля в лапках, кому й перенесення рядка всередині них.
- `DataStorageException` — власний виняток зі збереженою першопричиною
  (`cause`), яким повідомляються помилки збереження/відновлення.
- `ProductParser.fromFields(Map<String, String>)` — предметна логіка
  відновлення товару зі стовпців CSV (це знає лише парсер, не експортер).
- `Main` будує `Repository<Product>`, експортує його у `out/products.csv`,
  читає файл назад і звіряє відновлені товари з початковими (round-trip).

## Збірка і запуск

```
./mvnw verify
java -jar target/lab05.jar --input data/input.csv --output out/report.txt
```

Після запуску, крім `out/report.txt`, з'являється `out/products.csv` —
CSV-експорт усього сховища, і в консолі видно результат round-trip перевірки.

## Структура проєкту

- `src/main/java/ua/lpnu/kzp/Main.java` — читання файлу, звіт, збереження й round-trip.
- `src/main/java/ua/lpnu/kzp/Repository.java` — параметризоване сховище `Repository<T>`.
- `src/main/java/ua/lpnu/kzp/CsvColumn.java` — анотація стовпця CSV.
- `src/main/java/ua/lpnu/kzp/CsvExporter.java` — універсальний рефлексивний експортер.
- `src/main/java/ua/lpnu/kzp/CsvParser.java` — машина станів для читання CSV-документа.
- `src/main/java/ua/lpnu/kzp/DataStorageException.java` — власний виняток предметної області.
- `src/main/java/ua/lpnu/kzp/Product.java`, `Laptop.java`, `Peripheral.java`, `ProductKind.java` — ієрархія товарів (з лаби 3), поля `Product` анотовані `@CsvColumn`.
- `src/main/java/ua/lpnu/kzp/ProductParser.java` — розбір вхідного CSV (`fromCsv`) і відновлення після round-trip (`fromFields`).
- `src/main/java/ua/lpnu/kzp/ProductQueries.java` — функціональні запити через Stream API (з лаби 4).
- `src/main/java/ua/lpnu/kzp/WarrantyStock.java` — record "гарантія + залишок".
- `src/main/java/ua/lpnu/kzp/VersionInfo.java` — версія й номер збірки.
- `src/test/java/ua/lpnu/kzp/` — модульні тести (JUnit 5).

## Дотримання академічної доброчесності

Робота виконана з використанням ШІ-асистента (Claude, Anthropic) як інструмента
допомоги у написанні коду, тестів і документації. Усі рішення щодо вимог
варіанта та структури проєкту узгоджені зі студентом.
