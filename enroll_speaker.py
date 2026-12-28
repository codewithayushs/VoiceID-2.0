
from pathlib import Path
from tempfile import TemporaryDirectory

from src.mic import record_audio
from src.registration import SpeakerRegistry
from src.preferences import initialize_preferences

registry = SpeakerRegistry()
initialize_preferences()

profile_name = input("Enter your profile name: ").strip()

if not profile_name or profile_name.lower() == "guest":
    raise SystemExit("Invalid profile name.")

if profile_name in registry.profiles:
    raise SystemExit("Profile already exists.")

with TemporaryDirectory() as folder:

    audio_files = []

    for i in range(5):

        input(f"\nPress Enter to record sample {i+1}/5")

        audio_file = str(
            Path(folder) / f"sample_{i+1}.wav"
        )

        record_audio(audio_file, duration=10)

        audio_files.append(audio_file)

    registry.register(profile_name, audio_files)

print("\nVoice registration successful!")
print("Registered profiles:", registry.list_profiles())
