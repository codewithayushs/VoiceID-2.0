
from pathlib import Path
from tempfile import TemporaryDirectory

from src.mic import record_audio
from src.speech_to_text import transcribe_audio
from src.system_control import execute_system_command
from src.text_to_speech import speak


speak("welcome ayush !!!")


while True:

    choice = input("\nPress Enter to speak or Q to quit: ")

    if choice.lower() == "q":

        speak("bye.")
        break

    with TemporaryDirectory() as folder:

        audio_file = str(Path(folder) / "command.wav")

        record_audio(audio_file, duration=5)

        result = transcribe_audio(audio_file)

        text = result["text"]

        print("Command:", text)

        response = execute_system_command(text)

        print("Response:", response)

        speak(response)
