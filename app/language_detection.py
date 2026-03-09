from langdetect import detect

SUPPORTED_LANGUAGES = {
    "en": "English",
    "hi": "Hindi",
    "te": "Telugu"
}

def detect_language(text):

    try:
        lang = detect(text)

        if lang in SUPPORTED_LANGUAGES:
            return lang
        else:
            return "en"

    except:
        return "en"