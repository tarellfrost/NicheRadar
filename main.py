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


def main():
    videos = load_videos(SAMPLE_PATH)
    for video in videos:
        print(format_video(video))


if __name__ == "__main__":
    main()
