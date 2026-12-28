
from src.registration import SpeakerRegistry
from src.recognition import recognize_speaker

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

test_files = [
    "samples/SpeakerA.flac",
    "samples/SpeakerB.flac",
    "samples/Speakeru.flac"
]

for audio_file in test_files:

    print("\nTesting:", audio_file)

    profile, score = recognize_speaker(
        registry,
        audio_file,
        threshold=0.50
    )

    print("Suggested profile:", profile)

    if score is not None:
        print("Similarity score:", round(score, 4))
