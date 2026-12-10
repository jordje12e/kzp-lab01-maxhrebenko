"""Аргументи командного рядка та межа обробки помилок (CLI) для лабораторної № 7."""

from __future__ import annotations

import sys
from pathlib import Path

from kzp_lab07.errors import DataError
from kzp_lab07.loader import load_products
from kzp_lab07.reporting import format_report, format_support_summary, write_report


def main(argv: list[str] | None = None) -> int:
    """Читає CSV, будує об'єкти товарів, записує звіт і виводить підсумок супроводу.

    Повертає 0 після успіху та ненульовий код для очікуваної помилки даних чи
    помилки файлової системи. У вихідний файл записується лише format_report
    (той самий зовнішній формат, що й у лабораторній № 6); підсумок супроводу
    друкується додатково у stdout.
    """
    args = sys.argv[1:] if argv is None else argv
    if len(args) != 2:
        print("Використання: kzp-lab07 <вхідний.csv> <вихідний.txt>", file=sys.stderr)
        return 2

    input_path = Path(args[0])
    output_path = Path(args[1])

    try:
        products = load_products(input_path)
    except DataError as error:
        print(f"Помилка вхідних даних: {error}", file=sys.stderr)
        return 1
    except OSError as error:
        print(f"Не вдалося прочитати {input_path}: {error}", file=sys.stderr)
        return 1

    report = format_report(products)
    try:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        write_report(output_path, report)
    except OSError as error:
        print(f"Не вдалося записати {output_path}: {error}", file=sys.stderr)
        return 1

    print(report, end="")
    print(format_support_summary(products), end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
