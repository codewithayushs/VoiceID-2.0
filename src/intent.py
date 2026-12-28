
def detect_intent(text):

    text = text.lower().strip()

    music_keywords = [
        "music", "song", "songs",
        "rap", "gaana", "gana",
        "गाना", "संगीत", "म्यूजिक"
    ]

    greeting_keywords = [
        "hello", "hi", "hey",
        "namaste", "नमस्ते"
    ]

    if not text:
        return "NO_SPEECH"

    if any(word in text for word in music_keywords):
        return "PLAY_MUSIC"

    if "weather" in text or "मौसम" in text:
        return "GET_WEATHER"

    if any(word in text.split()
           for word in greeting_keywords):
        return "GREETING"

    return "GENERAL_QUERY"
