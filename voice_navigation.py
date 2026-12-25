import os

import geocoder
import playsound
import requests
import sounddevice as sd
import torch
from gtts import gTTS
from scipy.io.wavfile import write


def record_audio(duration=6, sample_rate=16000, filename="recorded_audio.wav"):
    """Record from the default microphone and save as a .wav file."""
    print("Recording... Please speak clearly.")
    audio = sd.rec(int(duration * sample_rate), samplerate=sample_rate, channels=1, dtype="float32")
    sd.wait()
    write(filename, sample_rate, audio.squeeze())
    return filename


def get_directions(origin, destination):
    """Request walking directions from the maps API."""
    params = {
        "mode": "walking",
        "origin": origin,
        "destination": destination,
        "key": os.environ["MAPS_API_KEY"],
    }
    response = requests.get("https://maps.gomaps.pro/maps/api/directions/json", params=params)
    print(response.text)


def text_to_speech(text, lang="en", filename="output_audio.mp3"):
    """Turn text into speech and play it."""
    gTTS(text=text, lang=lang, slow=False).save(filename)
    playsound.playsound(filename)


if __name__ == "__main__":
    model = torch.load("whisper_model(medium).pth", weights_only=False)

    while input("Press 'k' to start recording: ").lower() != "k":
        pass
    destination = model.transcribe(record_audio(), language="en")["text"]
    print("Transcription:", destination)

    g = geocoder.ip("me")
    if g.latlng:
        origin = f"{g.latlng[0]},{g.latlng[1]}"
    else:
        origin = input("Enter the starting location: ")

    get_directions(origin, destination)
    text_to_speech(destination)
