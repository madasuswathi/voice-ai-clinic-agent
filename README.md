# Real-Time Multilingual Voice AI Agent

AI system that allows patients to book clinical appointments using voice.

## Features

- Speech to Text
- Language Detection
- Multilingual Support (English, Hindi, Telugu)
- Appointment Booking
- Appointment Cancellation
- Appointment Rescheduling
- Text to Speech Response
- Context Memory

## Technologies Used

Python  
FastAPI  
SpeechRecognition  
gTTS  
LangDetect  
Docker

## Run Project

Install dependencies:

pip install -r requirements.txt

Run server:

uvicorn app.main:app --reload

Open browser:

http://127.0.0.1:8000/voice-agent