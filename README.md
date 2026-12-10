# Лабораторна робота № 7 — Об'єктно-орієнтована обробка даних у Python

Курс «Кросплатформні засоби програмування», спеціальність «Комп'ютерна інженерія»,
варіант 10 («Магазин техніки»).

Перебудова Python-застосунку лабораторної № 6: словникові записи перетворено на
об'єкти з власною поведінкою (`Product` → `Laptop` / `Peripheral`). CSV-поля та
зовнішній формат звіту (`format_report`) не змінилися — це перевіряється тестом
сумісності `tests/test_compatibility.py`.

## Структура

```
src/kzp_lab07/
├── __init__.py    # публічний API
├── models.py      # Product/Laptop/Peripheral, протокол Supported, @dataclass InventorySummary
├── loader.py      # CSV-рядок → об'єкт товару (валідація й номер рядка в помилці)
├── analysis.py    # відбір, агрегування, підсумок складу (без перевірки підтипу)
├── reporting.py   # текстовий звіт (сумісний із лабою № 6) + підсумок супроводу
├── errors.py      # DataError
└── cli.py         # аргументи командного рядка, коди завершення
```

## Предметна модель (варіант 10)

- **Базовий клас** `Product` — спільний стан (`name`, `category`, `price`, `warranty`,
  `stock`), властивості `price`/`stock` із валідацією (невід'ємні значення), контракт
  `support_cost()`.
- **Підтипи** `Laptop` і `Peripheral` — різні формули `support_cost()` (вартість
  супроводу за ціною й гарантією); тип визначається з наявного поля `category` у CSV
  (нове поле не додається).
- **Протокол** `Supported` + функція `highest_support_cost(products)` — працює з
  обома підтипами через якісну (duck) типізацію, без `isinstance`.
- **Підсумок** `InventorySummary` (`@dataclass(frozen=True)`) — кількість, вартість
  складу (`price * stock` сумарно), середня ціна.

## Запуск

```bash
python -m venv .venv
source .venv/Scripts/activate   # Windows Git Bash
# source .venv/bin/activate      # Linux/macOS
python -m pip install -e ".[dev]"

python -m pytest
ruff check .
ruff format --check .

kzp-lab07 data/input.csv out/report.txt
```

У вихідний файл записується той самий зовнішній звіт, що й у лабораторній № 6;
підсумок об'єктної моделі (вартість складу, найдорожчий супровід) додатково
друкується у stdout.

## Тести

`tests/test_models.py`, `test_loader.py`, `test_analysis.py`, `test_reporting.py`,
`test_cli.py` — поведінка властивостей, dataclass, підтипів, протоколу й CLI.
`tests/test_compatibility.py` — доводить, що об'єктний звіт на `data/input.csv`
побайтово збігається зі звітом лабораторної № 6.

## CI

GitHub Actions (`.github/workflows/ci.yml`) запускає `pytest`, `ruff check`,
`ruff format --check` і збирає wheel на Ubuntu, Windows і macOS.
