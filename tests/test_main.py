from main import format_video, group_by_channel, sort_by_views


def test_sort_by_views_puts_most_viewed_first():
    # Arrange: three fake videos in a mixed-up order
    videos = [
        {"video_id": "a", "view_count": 500},
        {"video_id": "b", "view_count": 9000},
        {"video_id": "c", "view_count": 40},
    ]

    # Act
    result = sort_by_views(videos)

    # Assert: compare just the IDs so a failure message is easy to read
    assert [v["video_id"] for v in result] == ["b", "a", "c"]


def test_sort_by_views_does_not_change_original_list():
    videos = [
        {"video_id": "a", "view_count": 500},
        {"video_id": "b", "view_count": 9000},
    ]

    sort_by_views(videos)

    # The caller's list must keep its original order (no side effects)
    assert [v["video_id"] for v in videos] == ["a", "b"]


def test_group_by_channel_puts_videos_with_their_channel():
    videos = [
        {"video_id": "a", "channel_id": "chan_x"},
        {"video_id": "b", "channel_id": "chan_y"},
        {"video_id": "c", "channel_id": "chan_x"},
    ]

    groups = group_by_channel(videos)

    assert set(groups) == {"chan_x", "chan_y"}
    assert [v["video_id"] for v in groups["chan_x"]] == ["a", "c"]
    assert [v["video_id"] for v in groups["chan_y"]] == ["b"]


def test_group_by_channel_with_no_videos_returns_empty_dict():
    assert group_by_channel([]) == {}


def test_format_video_adds_commas_to_views():
    video = {"view_count": 145000, "title": "Some Title", "channel_title": "Some Channel"}

    line = format_video(video)

    assert "145,000 views" in line
    assert "Some Title" in line
