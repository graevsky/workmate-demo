from __future__ import annotations
import argparse

from report import rendered_reports


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="CLI генератор отчетов по видео на основе CSV файлов."
    )

    parser.add_argument(
        "--files",
        nargs="+",
        required=True,
        help="Пути к CSV файлам с информацией о видео.",
    )

    parser.add_argument(
        "--report",
        required=True,
        choices=rendered_reports(),
        help="Название отчета для генерации.",
    )

    return parser


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = build_parser()
    return parser.parse_args(argv)
