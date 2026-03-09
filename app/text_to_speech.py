from gtts import gTTS

def speak(text, lang="en"):

    supported = ["en", "hi", "te"]

    if lang not in supported:
        lang = "en"

    tts = gTTS(text=text, lang=lang)

    tts.save("response.mp3")

    print("Audio response generated")