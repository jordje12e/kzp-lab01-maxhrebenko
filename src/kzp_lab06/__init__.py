"""Публічний мінімальний API пакета kzp_lab06 (лабораторна робота № 6)."""

from kzp_lab06.analysis import (
    category_totals,
    filter_in_stock,
    names_sorted,
    summarize,
    unique_categories,
)
from kzp_lab06.errors import DataError
from kzp_lab06.loader import load_records, parse_record, read_rows
from kzp_lab06.reporting import format_report, write_report

__all__ = [
    "DataError",
    "category_totals",
    "filter_in_stock",
    "format_report",
    "load_records",
    "names_sorted",
    "parse_record",
    "read_rows",
    "summarize",
    "unique_categories",
    "write_report",
]
