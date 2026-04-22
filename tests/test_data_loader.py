from data_loader import Video, load_video, load_videos


def test_load_video_reads_rows(tmp_path):
    file_path = tmp_path / "stats.csv"
    file_path.write_text(
        "title,ctr,retention_rate,views,likes,avg_watch_time\n"
        "A,18.2,35,100,50,120\n"
        "B,22.5,28,200,75,180\n",
        encoding="utf-8",
    )

    videos = load_video(str(file_path))

    assert videos == [
        Video(title="A", ctr=18.2, retention_rate=35.0),
        Video(title="B", ctr=22.5, retention_rate=28.0),
    ]


def test_load_videos_combines_multiple_files(tmp_path):
    file1 = tmp_path / "stats1.csv"
    file2 = tmp_path / "stats2.csv"

    file1.write_text(
        "title,ctr,retention_rate,views,likes,avg_watch_time\n"
        "A,18.2,35,100,50,120\n",
        encoding="utf-8",
    )
    file2.write_text(
        "title,ctr,retention_rate,views,likes,avg_watch_time\n"
        "B,22.5,28,200,75,180\n",
        encoding="utf-8",
    )

    videos = load_videos([str(file1), str(file2)])

    assert videos == [
        Video(title="A", ctr=18.2, retention_rate=35.0),
        Video(title="B", ctr=22.5, retention_rate=28.0),
    ]
