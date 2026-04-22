from data_loader import Video
from report import get_report, render_report


def test_clickbait_report_filters_and_sorts():
    videos = [
        Video(title="A", ctr=18.2, retention_rate=35),
        Video(title="B", ctr=25.0, retention_rate=22),
        Video(title="C", ctr=16.5, retention_rate=42),
        Video(title="D", ctr=14.0, retention_rate=20),
        Video(title="E", ctr=22.5, retention_rate=28),
    ]

    report = get_report("clickbait")
    rows = report.build_rows(videos)

    assert rows == [
        ("B", 25.0, 22),
        ("E", 22.5, 28),
        ("A", 18.2, 35),
    ]


def test_render_report_returns_table():
    videos = [
        Video(title="A", ctr=25.0, retention_rate=22),
        Video(title="B", ctr=18.2, retention_rate=35),
    ]

    output = render_report("clickbait", videos)

    assert "title" in output
    assert "ctr" in output
    assert "retention_rate" in output
    assert "A" in output
    assert "B" in output
