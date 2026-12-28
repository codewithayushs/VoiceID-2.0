
from src.wake_word import wait_for_wake_word
from src.text_to_speech import speak


try:

    while True:

        if wait_for_wake_word():

            speak("Yes, how can I help you?")

except KeyboardInterrupt:

    print("\nAssistant stopped.")
