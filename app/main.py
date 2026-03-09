from fastapi import FastAPI
from app.speech_to_text import convert_speech_to_text
from app.text_to_speech import speak
from app.language_detection import detect_language
from app.llm_agent import process_user_request
from app.appointment_service import book_appointment, cancel_appointment, reschedule_appointment
from app.memory_store import store_context

app = FastAPI()

@app.get("/")
def home():

    return {"message":"Voice AI Agent Running"}

@app.get("/voice-agent")
def voice_agent():

    text = convert_speech_to_text()

    language = detect_language(text)

    intent = process_user_request(text)

    if intent == "book":

        response = book_appointment("patient","20 June","Dr Kumar")

    elif intent == "cancel":

        response = cancel_appointment("patient")

    elif intent == "reschedule":

        response = reschedule_appointment("patient","25 June")

    else:

        response = "Sorry I didn't understand"

    store_context("patient",text)

    speak(response,language)

    return {
        "user_input":text,
        "language":language,
        "intent":intent,
        "response":response
    }