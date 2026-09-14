#!/usr/bin/env python3
"""Extract every frame from a video and print its FPS."""

import argparse
import json
import subprocess
from pathlib import Path


def run(command):
    return subprocess.run(command, check=True, text=True, capture_output=True)


def parse_fraction(value):
    if not value or value == "0/0":
        return None
    numerator, denominator = value.split("/", 1)
    denominator = float(denominator)
    if denominator == 0:
        return None
    return float(numerator) / denominator


def probe_fps(video_path):
    result = run(
        [
            "ffprobe",
            "-v",
            "error",
            "-select_streams",
            "v:0",
            "-show_entries",
            "stream=avg_frame_rate,r_frame_rate",
            "-of",
            "json",
            str(video_path),
        ]
    )
    data = json.loads(result.stdout)
    streams = data.get("streams", [])
    if not streams:
        raise RuntimeError(f"no video stream found in {video_path}")

    stream = streams[0]
    fps = parse_fraction(stream.get("avg_frame_rate")) or parse_fraction(stream.get("r_frame_rate"))
    if fps is None:
        raise RuntimeError("could not determine FPS")
    return fps


def extract_frames(video_path, output_dir):
    output_dir.mkdir(parents=True, exist_ok=True)
    pattern = output_dir / "frame_%06d.png"
    subprocess.run(
        [
            "ffmpeg",
            "-hide_banner",
            "-i",
            str(video_path),
            "-vsync",
            "0",
            str(pattern),
        ],
        check=True,
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "video",
        nargs="?",
        default="~/Downloads/C0691.MP4",
        help="video file to extract, default: ~/Downloads/C0691.MP4",
    )
    parser.add_argument(
        "-o",
        "--output-dir",
        default="~/Downloads/C0691_frames",
        help="directory for output images, default: ~/Downloads/C0691_frames",
    )
    args = parser.parse_args()

    video_path = Path(args.video).expanduser().resolve()
    output_dir = Path(args.output_dir).expanduser().resolve()

    if not video_path.is_file():
        raise SystemExit(f"video file does not exist: {video_path}")

    fps = probe_fps(video_path)
    print(f"FPS: {fps:.6g}")
    print(f"Extracting frames to: {output_dir}")
    extract_frames(video_path, output_dir)


if __name__ == "__main__":
    main()
