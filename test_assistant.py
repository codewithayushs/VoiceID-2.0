
from pathlib import Path
from tempfile import TemporaryDirectory

from src.registration import SpeakerRegistry
from src.preferences import initialize_preferences
from src.mic import record_audio
from src.assistant import process_command

registry = SpeakerRegistry()

initialize_preferences()

while True:

    choice = input(
        "\nPress Enter to speak or Q to quit: "
    )

    if choice.lower() == "q":
        break

    with TemporaryDirectory() as folder:

        audio_file = str(
            Path(folder) / "command.wav"
        )

        record_audio(audio_file, duration=7)

        result = process_command(
            registry,
            audio_file
        )

        print("\n--- VoiceID Assistant ---")

        for key, value in result.items():

            print(f"{key}: {value}")
