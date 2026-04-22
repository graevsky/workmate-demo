from __future__ import annotations

from cli import parse_args
from data_loader import load_videos
from report import render_report


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    videos = load_videos(args.files)
    report_output = render_report(args.report, videos)
    print(report_output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
