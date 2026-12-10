from pathlib import Path

import pytest

from kzp_lab06.errors import DataError
from kzp_lab06.loader import load_records, parse_record, read_rows


def test_read_rows_returns_dict_per_row(tmp_path: Path) -> None:
    csv_path = tmp_path / "input.csv"
    csv_path.write_text(
        "name,category,price,warranty,stock\nМиша,Периферія,500,6,3\n", encoding="utf-8"
    )

    rows = read_rows(csv_path)

    assert rows == [
        {"name": "Миша", "category": "Периферія", "price": "500", "warranty": "6", "stock": "3"}
    ]


def test_parse_record_converts_numeric_fields() -> None:
    record = parse_record(
        {
            "name": " Миша ",
            "category": " Периферія ",
            "price": "500",
            "warranty": "6",
            "stock": "3",
        },
        1,
    )

    assert record == {
        "name": "Миша",
        "category": "Периферія",
        "price": 500.0,
        "warranty": 6,
        "stock": 3,
    }


def test_parse_record_rejects_bad_number() -> None:
    with pytest.raises(DataError, match="Рядок 2"):
        parse_record(
            {
                "name": "Миша",
                "category": "Периферія",
                "price": "не число",
                "warranty": "6",
                "stock": "3",
            },
            2,
        )


def test_parse_record_rejects_missing_column() -> None:
    with pytest.raises(DataError, match="відсутній стовпець"):
        parse_record({"name": "Миша", "category": "Периферія", "price": "500", "stock": "3"}, 3)


def test_parse_record_rejects_empty_value() -> None:
    with pytest.raises(DataError):
        parse_record(
            {"name": "", "category": "Периферія", "price": "500", "warranty": "6", "stock": "3"}, 4
        )


def test_load_records_keeps_duplicate_rows_separate(tmp_path: Path) -> None:
    csv_path = tmp_path / "input.csv"
    csv_path.write_text(
        "name,category,price,warranty,stock\nМиша,Периферія,500,6,3\nМиша,Периферія,500,6,2\n",
        encoding="utf-8",
    )

    records = load_records(csv_path)

    assert len(records) == 2
    assert records[0]["name"] == records[1]["name"]
    assert records[0]["stock"] != records[1]["stock"]


def test_load_records_on_header_only_file_returns_empty_list(tmp_path: Path) -> None:
    csv_path = tmp_path / "input.csv"
    csv_path.write_text("name,category,price,warranty,stock\n", encoding="utf-8")

    assert load_records(csv_path) == []
