import speech_recognition as sr
from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()


client = OpenAI(api_key = os.getenv("OPENAI_API_KEY"))


# obtain audio from the microphone
r = sr.Recognizer()
with sr.Microphone(device_index=3) as source:
    print("Say something!")
    audio = r.record(source, duration=2)
    with open('speech.wav', 'wb') as file:
        wav_data = audio.get_wav_data()
        file.write(wav_data)

# recognize speech using whisper
try:
    audio_file = open("speech.wav", "rb")
    transcript = client.audio.transcriptions.create(
        model="whisper-1", 
        file=audio_file, 
        response_format="text"
    )
except sr.UnknownValueError:
    print("Whisper could not understand audio")
except sr.RequestError as e:
    print("Could not request results from Whisper")
