"""Тести межі командного рядка: коди завершення для кожного сценарію."""

from __future__ import annotations

from kzp_lab07.cli import main

_VALID_CSV = (
    "name,category,price,warranty,stock\n"
    "Lenovo IdeaPad 3,Ноутбук,24999.0,24,5\n"
    "Logitech MX Master 3,Периферія,2999.0,12,7\n"
)


def test_main_returns_zero_on_success(tmp_path, capsys) -> None:
    """Успішний прогін повертає 0, записує звіт і друкує підсумок супроводу."""
    input_path = tmp_path / "input.csv"
    output_path = tmp_path / "out" / "report.txt"
    input_path.write_text(_VALID_CSV, encoding="utf-8")

    exit_code = main([str(input_path), str(output_path)])

    assert exit_code == 0
    assert output_path.exists()
    assert "Записів: 2" in output_path.read_text(encoding="utf-8")
    assert "Вартість складу" in capsys.readouterr().out


def test_main_returns_two_on_wrong_argument_count() -> None:
    """Невірна кількість аргументів повертає код 2 (помилка використання)."""
    assert main([]) == 2
    assert main(["only-one-argument"]) == 2


def test_main_returns_one_on_missing_input_file(tmp_path) -> None:
    """Відсутній вхідний файл повертає код 1 (помилка файлової системи)."""
    missing = tmp_path / "does-not-exist.csv"
    output_path = tmp_path / "report.txt"
    assert main([str(missing), str(output_path)]) == 1


def test_main_returns_one_on_corrupted_data(tmp_path) -> None:
    """Пошкоджені дані повертають код 1 (помилка даних), а не traceback."""
    input_path = tmp_path / "input.csv"
    output_path = tmp_path / "report.txt"
    input_path.write_text(
        "name,category,price,warranty,stock\nBad,Ноутбук,not-a-number,12,1\n", encoding="utf-8"
    )
    assert main([str(input_path), str(output_path)]) == 1
