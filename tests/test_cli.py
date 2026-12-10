from pathlib import Path

from kzp_lab06.cli import main


def test_main_returns_zero_and_writes_report_for_valid_input(tmp_path: Path) -> None:
    input_csv = tmp_path / "input.csv"
    input_csv.write_text(
        "name,category,price,warranty,stock\nМиша,Периферія,500,6,3\n", encoding="utf-8"
    )
    output_txt = tmp_path / "out" / "report.txt"

    exit_code = main([str(input_csv), str(output_txt)])

    assert exit_code == 0
    assert "Записів: 1" in output_txt.read_text(encoding="utf-8")


def test_main_returns_nonzero_for_bad_csv(tmp_path: Path) -> None:
    input_csv = tmp_path / "input.csv"
    input_csv.write_text(
        "name,category,price,warranty,stock\nМиша,Периферія,хибно,6,3\n", encoding="utf-8"
    )
    output_txt = tmp_path / "out" / "report.txt"

    exit_code = main([str(input_csv), str(output_txt)])

    assert exit_code == 1
    assert not output_txt.exists()


def test_main_returns_nonzero_for_missing_input_file(tmp_path: Path) -> None:
    exit_code = main([str(tmp_path / "does-not-exist.csv"), str(tmp_path / "out.txt")])

    assert exit_code == 1


def test_main_requires_exactly_two_arguments() -> None:
    assert main([]) == 2
