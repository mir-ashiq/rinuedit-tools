# Contributing

Pick an [open issue](https://github.com/rinu7/rinuedit-tools/issues) or describe the change you want to make in a new issue. For an existing issue, leave a comment so others know you're working on it.

## Set up a checkout

Install Python 3.9 or newer and make sure `ffmpeg` and `ffprobe` are on your PATH. Clone your fork and install the CLI in editable mode.

```sh
python -m pip install -e .
rinuedit-clip --help
```

## Check a change

Generate a small fixture so you can test with a file you can share and regenerate.

```sh
ffmpeg -f lavfi -i testsrc2=size=160x90:rate=24 -t 3 -c:v libx264 fixture.mp4
rinuedit-clip fixture.mp4 sample.mp4 --start 0.5 --duration 1
ffprobe -v error -show_entries stream=codec_name,codec_type -of compact sample.mp4
```

Use a new output file name each time. In your pull request, explain what changed and include the commands you ran and the results you observed. For bugs, include your OS and the output of `python --version` and `ffmpeg -version`. Please use generated or shareable clips when reporting problems.
