
from pathlib import Path
from tempfile import TemporaryDirectory

from src.mic import record_audio
from src.speech_to_text import transcribe_audio

with TemporaryDirectory() as folder:

    audio_file = str(
        Path(folder) / "command.wav"
    )

    record_audio(audio_file, duration=7)

    result = transcribe_audio(audio_file)

    print("\n--- Speech Recognition ---")

    print("Text:", result["text"])

    print("Language:", result["language"])

    print(
        "Language probability:",
        result["language_probability"]
    )
