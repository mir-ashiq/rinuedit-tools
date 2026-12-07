import json
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "clip.py"


@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "requires FFmpeg")
class ExportTests(unittest.TestCase):
    def test_export_and_preserve_existing_output(self):
        with TemporaryDirectory() as directory:
            source = Path(directory) / "source video.mp4"
            output = Path(directory) / "clip.mp4"
            subprocess.run([
                "ffmpeg", "-v", "error", "-f", "lavfi", "-i",
                "testsrc2=size=64x64:rate=10", "-t", "1", "-c:v", "libx264", str(source),
            ], check=True)
            command = [sys.executable, str(SCRIPT), str(source), str(output), "--duration", "0.5"]
            subprocess.run(command, check=True)
            probe = subprocess.check_output([
                "ffprobe", "-v", "error", "-show_entries", "stream=codec_name,nb_frames",
                "-of", "json", str(output),
            ])
            stream, = json.loads(probe)["streams"]
            self.assertEqual(stream["codec_name"], "h264")
            self.assertEqual(int(stream["nb_frames"]), 5)
            original = output.read_bytes()
            retry = subprocess.run(command, capture_output=True, text=True)
            self.assertNotEqual(retry.returncode, 0)
            self.assertIn("already exists", retry.stderr)
            self.assertEqual(output.read_bytes(), original)
