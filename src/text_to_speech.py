
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory


def speak(text):

    if not text:
        return

    with TemporaryDirectory() as folder:

        audio_file = str(Path(folder) / "response.wav")

        subprocess.run(
            [
                "espeak-ng",
                "-v", "en",
                "-s", "155",
                "-w", audio_file,
                "--", str(text)
            ],
            check=True
        )

        subprocess.run(
            ["paplay", audio_file],
            check=True
        )
