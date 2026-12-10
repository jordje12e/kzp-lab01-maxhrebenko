"""Тести формування та запису звіту."""

from __future__ import annotations

from kzp_lab07.models import Laptop, Peripheral
from kzp_lab07.reporting import format_report, format_support_summary, write_report

_PRODUCTS = [
    Laptop("Lenovo IdeaPad 3", "Ноутбук", 1000.0, 24, 5),
    Peripheral("Logitech MX Master 3", "Периферія", 100.0, 12, 7),
]


def test_format_report_contains_expected_lines() -> None:
    """Звіт містить кількість записів, вартість за категоріями й назви."""
    report = format_report(_PRODUCTS)
    assert "Записів: 2" in report
    assert "Вартість залишку [Ноутбук]: 5000.00" in report
    assert "Вартість залишку [Периферія]: 700.00" in report
    assert "Товарів у наявності: 2" in report
    assert report.endswith("\n")


def test_format_report_handles_empty_input() -> None:
    """Порожній вхід формує коректний, а не порожній текст."""
    report = format_report([])
    assert "Записів: 0" in report
    assert "Товарів у наявності: 0" in report


def test_format_support_summary_reports_stock_value_and_best_item() -> None:
    """Додатковий блок показує вартість складу та найдорожчий супровід."""
    summary_text = format_support_summary(_PRODUCTS)
    assert "Вартість складу: 5700.00 грн" in summary_text
    assert "Найдорожчий супровід:" in summary_text


def test_format_support_summary_handles_empty_input() -> None:
    """Порожній вхід повідомляє про відсутність найдорожчого товару, а не падає."""
    summary_text = format_support_summary([])
    assert "Найдорожчий супровід: немає" in summary_text


def test_write_report_creates_utf8_file(tmp_path) -> None:
    """Звіт записується у файл через явний UTF-8."""
    output = tmp_path / "report.txt"
    write_report(output, "Записів: 0\n")
    assert output.read_text(encoding="utf-8") == "Записів: 0\n"
