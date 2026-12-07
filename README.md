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

## Contribute

See [CONTRIBUTING.md](CONTRIBUTING.md) for local setup and [starter issues](https://github.com/rinu7/rinuedit-tools/labels/good%20first%20issue) for small changes you can pick up.

Distributed under the [MIT License](LICENSE).
