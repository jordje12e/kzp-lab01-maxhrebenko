from pathlib import Path

from kzp_lab06.reporting import format_report, write_report

_RECORDS = [
    {"name": "Миша", "category": "Периферія", "price": 500.0, "warranty": 6, "stock": 3},
    {"name": "Ноутбук X", "category": "Ноутбук", "price": 20000.0, "warranty": 24, "stock": 1},
]


def test_format_report_contains_counts_and_category_totals() -> None:
    report = format_report(_RECORDS)

    assert "Записів: 2" in report
    assert "Вартість залишку [Периферія]: 1500.00" in report
    assert "Вартість залишку [Ноутбук]: 20000.00" in report


def test_format_report_on_empty_list_has_zero_counts() -> None:
    report = format_report([])

    assert "Записів: 0" in report
    assert "Товарів у наявності: 0" in report


def test_write_report_writes_utf8_text(tmp_path: Path) -> None:
    output = tmp_path / "report.txt"
    write_report(output, "Готово\n")

    assert output.read_text(encoding="utf-8") == "Готово\n"
