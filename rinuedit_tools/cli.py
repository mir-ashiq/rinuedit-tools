#!/usr/bin/env python3
"""Export short, web-ready clips from local video files."""

import argparse
from decimal import Decimal, InvalidOperation
import os
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory


def seconds(value):
    """Parse a finite, nonnegative number of seconds."""
    try:
        number = Decimal(value)
    except InvalidOperation:
        raise argparse.ArgumentTypeError("enter a number of seconds") from None
    if not number.is_finite() or number < 0:
        raise argparse.ArgumentTypeError("seconds must be finite and nonnegative")
    return number


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="local input video")
    parser.add_argument("output", type=Path, help="new MP4 file")
    parser.add_argument("--start", type=seconds, default=Decimal(0))
    parser.add_argument("--duration", type=seconds, required=True)
    args = parser.parse_args()

    source = args.source.absolute()
    output = args.output.absolute()
    if args.duration <= 0:
        parser.error("--duration must be greater than zero")
    if not source.is_file():
        parser.error(f"input file does not exist: {source}")
    if output.suffix.lower() != ".mp4":
        parser.error("output filename must end in .mp4")
    if output.exists() or output.is_symlink():
        parser.error(f"output already exists: {output}")
    ffmpeg = shutil.which("ffmpeg")
    ffprobe = shutil.which("ffprobe")
    if not ffmpeg or not ffprobe:
        parser.error("install FFmpeg and make sure ffmpeg and ffprobe are on PATH")

    try:
        with TemporaryDirectory(dir=output.parent) as directory:
            clip = Path(directory) / "clip.mp4"
            subprocess.run(
                [
                    ffmpeg, "-hide_banner", "-loglevel", "error", "-nostdin",
                    "-ss", format(args.start, "f"), "-i", str(source),
                    "-t", format(args.duration, "f"),
                    "-map", "0:V:0", "-map", "0:a:0?",
                    "-vf", "pad=ceil(iw/2)*2:ceil(ih/2)*2",
                    "-c:v", "libx264", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-movflags", "+faststart", str(clip),
                ],
                check=True,
            )
            probe = subprocess.run(
                [
                    ffprobe, "-v", "error", "-select_streams", "v:0",
                    "-show_entries", "stream=index",
                    "-of", "csv=p=0", str(clip),
                ],
                check=True,
                capture_output=True,
                text=True,
            )
            if not probe.stdout.strip():
                parser.exit(1, "No video frames were exported. Check --start.\n")
            # Windows rename refuses to replace an existing destination.
            # On POSIX, link publishes the completed file with the same guarantee.
            if os.name == "nt":
                clip.rename(output)
            else:
                os.link(clip, output)
    except subprocess.CalledProcessError as error:
        parser.exit(1, f"Clip export failed (exit code {error.returncode}).\n")
    except OSError as error:
        parser.exit(1, f"Could not save the clip: {error}\n")


if __name__ == "__main__":
    main()
