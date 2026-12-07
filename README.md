# rinuedit-tools

Export a short MP4 from a local video using a start time and duration. The command encodes H.264 video and AAC audio when the source has audio, and arranges the MP4 for playback before the full file has downloaded.

## Install

Use Python 3.9 or newer and an FFmpeg build with `libx264` and AAC support. Put both `ffmpeg` and `ffprobe` on your PATH.

```sh
python -m pip install "git+https://github.com/rinu7/rinuedit-tools.git"
```

The command above requires Git. From a local checkout, run `python -m pip install .`.

## Export a clip

Export 8 seconds starting 12.5 seconds into a video.

```sh
rinuedit-clip "source video.mov" preview.mp4 --start 12.5 --duration 8
```

Omit `--start` to start at the beginning. The destination must end in `.mp4` and its parent directory must already exist. On macOS and Linux, use a destination filesystem that supports hard links. The command refuses to overwrite an existing file.

You can also run the same command from a checkout without installing the Python package.

```sh
python clip.py "source video.mov" preview.mp4 --start 12.5 --duration 8
```

## Export a clip on Windows

The commands work in PowerShell on an installed copy. Check that `ffmpeg` and `ffprobe` are on PATH.

```powershell
Get-Command ffmpeg, ffprobe
```

Each command should report a `Source` path. If either is missing, `rinuedit-clip` stops with `install FFmpeg and make sure ffmpeg and ffprobe are on PATH`.

Generate a test video, then export a clip from it. Double quotes keep file names with spaces together.

```powershell
ffmpeg -f lavfi -i testsrc2=size=160x90:rate=24 -t 3 -c:v libx264 "test video.mp4"
rinuedit-clip "test video.mp4" "holiday clip.mp4" --start 0.5 --duration 1
```

Confirm that the MP4 plays: inspect its streams with `ffprobe`, then open it in your default player.

```powershell
ffprobe -v error -show_entries stream=codec_name,codec_type -of compact "holiday clip.mp4"
Invoke-Item "holiday clip.mp4"
```

For the generated file, `ffprobe` prints `stream|codec_name=h264|codec_type=video`, and `Invoke-Item` opens the clip in your default player.

## Contribute

See [CONTRIBUTING.md](CONTRIBUTING.md) for local setup and [starter issues](https://github.com/rinu7/rinuedit-tools/labels/good%20first%20issue) for small changes you can pick up.

Distributed under the [MIT License](LICENSE).
