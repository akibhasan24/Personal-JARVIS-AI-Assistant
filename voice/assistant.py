print("ASSISTANT FILE LOADED")

import sounddevice as sd
import scipy.io.wavfile as wav
import speech_recognition as sr
import tempfile
import os
import subprocess


MICROPHONE_ID = 1
SAMPLE_RATE = 16000
RECORD_SECONDS = 5

recognizer = sr.Recognizer()


def speak(text):
    print("JARVIS:", text)

    safe_text = text.replace("'", "''")

    command = (
        "Add-Type -AssemblyName System.Speech; "
        "$speak = New-Object System.Speech.Synthesis.SpeechSynthesizer; "
        f"$speak.Speak('{safe_text}')"
    )

    subprocess.run(
        ["powershell", "-Command", command],
        capture_output=True
    )


def listen():
    print("Listening...")

    try:
        recording = sd.rec(
            int(RECORD_SECONDS * SAMPLE_RATE),
            samplerate=SAMPLE_RATE,
            channels=1,
            dtype="int16",
            device=MICROPHONE_ID
        )

        sd.wait()

        temp_file = tempfile.NamedTemporaryFile(
            delete=False,
            suffix=".wav"
        )

        temp_file.close()

        wav.write(
            temp_file.name,
            SAMPLE_RATE,
            recording
        )

        with sr.AudioFile(temp_file.name) as source:
            audio = recognizer.record(source)

        text = recognizer.recognize_google(audio)

        print("You:", text)

        return text.lower()

    except sr.UnknownValueError:
        speak("Sorry, I did not understand.")
        return ""

    except sr.RequestError:
        speak("Speech recognition service is unavailable.")
        return ""

    except Exception as error:
        print("Microphone error:", error)
        return ""

    finally:
        if "temp_file" in locals():
            if os.path.exists(temp_file.name):
                os.remove(temp_file.name)