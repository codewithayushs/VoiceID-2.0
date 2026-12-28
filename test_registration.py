
from src.registration import SpeakerRegistry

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
    [
        "samples/speaker2.wav"
    ]
)

print("Registered profiles:")
print(registry.list_profiles())

registry.delete("Profile_B")

print("Remaining profiles:")
print(registry.list_profiles())
