import os
import subprocess
import json


def get_video_duration(file_path: str) -> float:
    """Returns the duration of a video file in seconds using ffprobe."""
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Video file not found: {file_path}")

    cmd = [
        "ffprobe",
        "-v", "error",
        "-show_entries", "format=duration",
        "-of", "json",
        file_path,
    ]
    result = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    data = json.loads(result.stdout)
    return float(data["format"]["duration"])


def is_shorts_compatible(file_path: str, max_seconds: int = 60) -> bool:
    """Checks if the video fits within standard Shorts/Reels duration limits."""
    duration = get_video_duration(file_path)
    return duration <= max_seconds


def trim_video(input_path: str, output_path: str, start_sec: float, end_sec: float) -> str:
    """Trims a video clip between start_sec and end_sec without quality loss."""
    if not os.path.exists(input_path):
        raise FileNotFoundError(f"Input file not found: {input_path}")

    cmd = [
        "ffmpeg",
        "-y",
        "-i", input_path,
        "-ss", str(start_sec),
        "-to", str(end_sec),
        "-c", "copy",
        output_path,
    ]
    subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
    return output_path
