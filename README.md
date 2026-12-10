# КЗП — Лабораторна робота № 6

Варіант 10, домен "Магазин техніки". Самостійний Python-етап (не залежить від Java-лаб 1-5).

## Що робить програма

Читає CSV з товарами, перетворює текстові поля на типізовані значення
(`price: float`, `warranty: int`, `stock: int`), рахує підсумки (кількість,
вартість залишку за категорією, суму цін) і записує детермінований текстовий
звіт у файл.

## Встановлення й запуск

```bash
python -m venv .venv
source .venv/Scripts/activate      # Windows (Git Bash); macOS/Linux: source .venv/bin/activate
python -m pip install -e ".[dev]"

python -m pytest
ruff check .
ruff format --check .

python -m kzp_lab06.cli data/input.csv out/report.txt
# або, після встановлення пакета, те саме через точку входу:
kzp-lab06 data/input.csv out/report.txt
```

## Структура проєкту

```
src/kzp_lab06/
├── __init__.py    # публічний мінімальний API
├── errors.py      # DataError
├── loader.py      # читання CSV і перетворення на типізовані записи
├── analysis.py    # відбір, агрегування, summarize(*metrics, minimum_amount=0.0, **labels)
├── reporting.py   # формування й запис текстового звіту
└── cli.py         # аргументи командного рядка й межа обробки помилок
tests/             # pytest: завантаження, аналіз, звіт, CLI
data/input.csv     # вхідні дані (варіант 10)
```

## Формат CSV

```
name,category,price,warranty,stock
Lenovo IdeaPad 3,Ноутбук,24999.0,24,5
```

Пошкоджений рядок (хибне число, відсутній стовпець, порожнє значення)
перетворюється на `DataError` із номером рядка й назвою поля.

## Дотримання академічної доброчесності

Робота виконана з використанням ШІ-асистента (Claude, Anthropic) як інструмента
допомоги у написанні коду, тестів і документації. Усі рішення щодо вимог
варіанта та структури проєкту узгоджені зі студентом.
