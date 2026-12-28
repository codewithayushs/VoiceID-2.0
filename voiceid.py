import time
from pathlib import Path
from tempfile import TemporaryDirectory

from src.mic import record_audio
from src.registration import SpeakerRegistry
from src.preferences import initialize_preferences
from src.assistant import process_command
from src.system_control import execute_system_command
from src.text_to_speech import speak
from src.wake_word import wait_for_wake_word


registry = SpeakerRegistry()
initialize_preferences()

print("\n===== VoiceID Smart Assistant =====")
print("Registered profiles:", registry.list_profiles())

speak("I am ready bro.")


try:

    while True:

        # Wait for wake word
        wait_for_wake_word(registry)

        time.sleep(2)

        # Acknowledge activation
        speak("Yes, how can I help you?")

        try:

            with TemporaryDirectory() as folder:

                audio_file = str(
                    Path(folder) / "command.wav"
                )

                # Record user command
                record_audio(audio_file, duration=7)

                # Identify speaker and understand command
                result = process_command(
                    registry,
                    audio_file
                )

                profile = result["profile_name"]
                text = result["transcription"]
                intent = result["intent"]
                score = result["similarity_score"]

                print("\n===== VoiceID Response =====")
                print("Speaker:", profile)
                print("Similarity:", score)
                print("Command:", text)
                print("Intent:", intent)

                if not text.strip():
                    speak("I could not hear you.")
                    continue
                if profile != "Ayush":
                    print("Unauthorized speaker ignored.")
                    continue

                system_response = execute_system_command(text)

                if (
                    system_response
                    and system_response !=
                    "This command is not supported yet."
                ):
                    response = system_response

                else:
                    response = result["response"]

                print("Response:", response)

                speak(response)

        except Exception as error:

            print("Command error:", error)

        print("\nReturning to standby mode...")


except KeyboardInterrupt:

    print("\nVoiceID stopped.")
