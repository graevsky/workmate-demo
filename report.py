from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Iterable
from tabulate import tabulate

from data_loader import Video


class Report(ABC):
    name: str
    headers: tuple[str, ...] = ("title", "ctr", "retention_rate")

    @abstractmethod
    def build_rows(self, videos: Iterable[Video]) -> list[tuple[str, float, float]]:
        pass

    def render(self, videos: Iterable[Video]) -> str:
        rows = self.build_rows(videos)
        return tabulate(
            rows,
            headers=self.headers,
            tablefmt="grid",
            floatfmt=".15g",
        )


class VideoReport(Report):
    name = "clickbait"

    def build_rows(self, videos: Iterable[Video]) -> list[tuple[str, float, float]]:
        filtered_videos = [
            video for video in videos if video.ctr > 15 and video.retention_rate < 40
        ]

        filtered_videos.sort(key=lambda video: video.ctr, reverse=True)
        return [
            (video.title, video.ctr, video.retention_rate) for video in filtered_videos
        ]


REPORTS: dict[str, Report] = {VideoReport.name: VideoReport()}


def rendered_reports() -> list[str]:
    return sorted(REPORTS.keys())


def get_report(report_name: str) -> Report:
    try:
        return REPORTS[report_name]
    except KeyError as E:
        available_reports = ", ".join(rendered_reports())
        raise ValueError(
            f"Отчет {report_name} не найден. Доступные отчеты: {available_reports}"
        ) from E


def render_report(report_name: str, videos: Iterable[Video]) -> str:
    report = get_report(report_name)
    return report.render(videos)
