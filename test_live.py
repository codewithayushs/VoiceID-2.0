
from pathlib import Path
from tempfile import TemporaryDirectory

from src.registration import SpeakerRegistry
from src.recognition import recognize_speaker
from src.mic import record_audio


registry = SpeakerRegistry()

registry.register(
    "Profile_A",
    [
        "samples/speaker1a.wav",
        "samples/speaker1b.wav"
    ]
)

registry.register(
    "Profile_B",
    ["samples/speaker2.wav"]
)

while True:

    choice = input(
        "\nPress Enter to record or Q to quit: "
    )

    if choice.lower() == "q":
        break

    with TemporaryDirectory() as folder:

        audio_file = str(
            Path(folder) / "live_test.wav"
        )

        record_audio(audio_file, duration=5)

        profile, score = recognize_speaker(
            registry,
            audio_file,
            threshold=0.50
        )

        print("\n--- Recognition Result ---")
        print("Suggested profile:", profile)

        if score is not None:
            print("Similarity:", round(score, 4))
