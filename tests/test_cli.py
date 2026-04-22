from __future__ import annotations

import pytest

from cli import parse_args


def test_parse_args_valid(tmp_path):
    file_1 = tmp_path / "stats.csv"
    file_2 = tmp_path / "stats2.csv"

    file_1.write_text(
        "title,ctr,retention_rate,views,likes,avg_watch_time\nA,20,30,100,50,120\n",
        encoding="utf-8",
    )
    file_2.write_text(
        "title,ctr,retention_rate,views,likes,avg_watch_time\nB,25,20,150,75,180\n",
        encoding="utf-8",
    )

    args = parse_args(["--files", str(file_1), str(file_2), "--report", "clickbait"])

    assert args.files == [str(file_1), str(file_2)]
    assert args.report == "clickbait"


def test_parse_args_invalid_report(tmp_path):
    file_1 = tmp_path / "stats1.csv"
    file_1.write_text(
        "title,ctr,retention_rate,views,likes,avg_watch_time\nA,20,30,100,50,120\n",
        encoding="utf-8",
    )

    with pytest.raises(SystemExit):
        parse_args(["--files", str(file_1), "--report", "unknown"])


def test_parse_args_missing_file():
    with pytest.raises(SystemExit):
        parse_args(["--files", "missing.csv", "--report", "clickbait"])
