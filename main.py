"""NicheRadar M0: load sample video records and print them."""

import json

SAMPLE_PATH = "samples/videos.json"


def load_videos(path):
    """Read a JSON file and return its list of video dictionaries."""
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def format_video(video):
    """Turn one video dictionary into a single readable line."""
    return f"{video['view_count']:>9,} views | {video['title']} | {video['channel_title']}"


def sort_by_views(videos):
    """Return a NEW list of videos, most-viewed first. The input is not changed."""
    return sorted(videos, key=lambda video: video["view_count"], reverse=True)


def group_by_channel(videos):
    """Return a dict mapping each channel_id to the list of its videos."""
    groups = {}
    for video in videos:
        channel_id = video["channel_id"]
        if channel_id not in groups:
            groups[channel_id] = []      # first time seeing this channel
        groups[channel_id].append(video)
    return groups


def main():
    videos = load_videos(SAMPLE_PATH)

    print("All videos, most-viewed first:")
    for video in sort_by_views(videos):
        print(format_video(video))

    print("\nVideos per channel:")
    for channel_id, channel_videos in group_by_channel(videos).items():
        print(f"  {channel_id}: {len(channel_videos)} video(s)")


if __name__ == "__main__":
    main()
