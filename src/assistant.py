
from src.recognition import recognize_speaker
from src.speech_to_text import transcribe_audio
from src.preferences import get_preferences
from src.intent import detect_intent


def process_command(registry, audio_file):

    # Step 1: Identify speaker
    profile, score = recognize_speaker(
        registry,
        audio_file,
        threshold=0.50
    )

    # Step 2: Convert speech into text
    transcription = transcribe_audio(audio_file)

    text = transcription["text"]

    # Step 3: Detect intent
    intent = detect_intent(text)

    # Step 4: Retrieve preferences
    preferences = None

    if profile != "Guest":
        preferences = get_preferences(profile)

    # Step 5: Generate response
    if intent == "NO_SPEECH":

        response = "I could not hear a command."

    elif intent == "PLAY_MUSIC":

        if preferences:

            genres = preferences["favorite_genres"]
            artists = preferences["favorite_artists"]

            if genres or artists:

                choices = ", ".join(genres + artists)

                response = (
                    f"How about some music from "
                    f"your favorites: {choices}?"
                )

            else:
                response = "What music would you like?"

        else:
            response = "What kind of music would you like?"

    elif intent == "GREETING":

        response = "Hello! How can I help you?"

    elif intent == "GET_WEATHER":

        response = "Weather integration is not available yet."

    else:

        response = "General AI integration is not available yet."

    return {
        "profile_name": profile,
        "similarity_score": (
            round(score, 4)
            if score is not None else None
        ),
        "transcription": text,
        "language": transcription["language"],
        "intent": intent,
        "response": response
    }
