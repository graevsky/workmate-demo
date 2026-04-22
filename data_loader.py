from __future__ import annotations

import csv
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

COLUMNS = {"title", "ctr", "retention_rate"}


@dataclass(frozen=True, slots=True)
class Video:
    title: str
    ctr: float
    retention_rate: float


def load_videos(paths: Iterable[str]) -> list[Video]:
    videos: list[Video] = []

    for path in paths:
        videos.extend(load_video(path))

    return videos


def load_video(path: str) -> list[Video]:
    path = Path(path)

    with path.open("r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        videos: list[Video] = []

        for _, row in enumerate(reader, start=2):
            title = (row.get("title") or "").strip()
            ctr = float(row.get("ctr") or 0)
            retention_rate = float(row.get("retention_rate") or 0)

            videos.append(Video(title, ctr, retention_rate))

    return videos
