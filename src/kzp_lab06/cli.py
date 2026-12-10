"""Аргументи командного рядка та межа обробки помилок (CLI) для лабораторної № 6."""

from __future__ import annotations

import sys
from pathlib import Path

from kzp_lab06.errors import DataError
from kzp_lab06.loader import load_records
from kzp_lab06.reporting import format_report, write_report


def main(argv: list[str] | None = None) -> int:
    """Читає CSV, будує звіт і записує його у вихідний файл.

    Повертає 0 після успіху та ненульовий код для очікуваної помилки даних чи
    помилки файлової системи. Повідомлення виводиться у stderr, а внутрішній
    traceback не підмінює зрозуміле пояснення.
    """
    args = sys.argv[1:] if argv is None else argv
    if len(args) != 2:
        print("Використання: kzp-lab06 <вхідний.csv> <вихідний.txt>", file=sys.stderr)
        return 2

    input_path = Path(args[0])
    output_path = Path(args[1])

    try:
        records = load_records(input_path)
    except DataError as error:
        print(f"Помилка вхідних даних: {error}", file=sys.stderr)
        return 1
    except OSError as error:
        print(f"Не вдалося прочитати {input_path}: {error}", file=sys.stderr)
        return 1

    report = format_report(records)
    try:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        write_report(output_path, report)
    except OSError as error:
        print(f"Не вдалося записати {output_path}: {error}", file=sys.stderr)
        return 1

    print(report, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
