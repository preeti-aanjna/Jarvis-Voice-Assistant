import os
import asyncio
import logging
import tempfile
import threading

import edge_tts
import pygame
import pyttsx3
import speech_recognition as sr

import config
import events

recognizer = sr.Recognizer()
pygame.mixer.init()
speak_lock = threading.Lock()   # ek baar mein sirf ek awaaz


# ===== Bolna (speak) =====
def pick_voice(text):
    """Devanagari akshar (अ, क...) hain to Hindi awaaz, warna English."""
    if any("ऀ" <= ch <= "ॿ" for ch in text):
        return config.VOICE_HINDI
    return config.VOICE_ENGLISH


def speak_offline(text):
    """Backup: internet na ho to purani pyttsx3 awaaz."""
    try:
        engine = pyttsx3.init()
        engine.say(text)
        engine.runAndWait()
        engine.stop()
        del engine
    except Exception as e:
        logging.error(f"Offline voice error: {e}")


def speak(text):
    with speak_lock:
        logging.info(f"Jarvis: {text}")
        previous_state = events.current_state
        events.set_state("speaking")
        events.emit("jarvis", text)

        path = os.path.join(tempfile.gettempdir(), "jarvis_voice.mp3")
        try:
            asyncio.run(edge_tts.Communicate(text, pick_voice(text)).save(path))
            pygame.mixer.music.load(path)
            pygame.mixer.music.play()
            while pygame.mixer.music.get_busy():
                pygame.time.Clock().tick(10)
            pygame.mixer.music.unload()   # file chhod do taaki agli baar overwrite ho sake
        except Exception as e:
            logging.error(f"Natural voice failed, using offline voice: {e}")
            speak_offline(text)
        finally:
            events.set_state(previous_state)


def reply(key, lang, *args):
    """config.RESPONSES se sahi bhasha ka jawab bolta hai."""
    text = config.RESPONSES[key][lang].format(*args)
    speak(text)


# ===== Sunna (listen) =====
def listen(timeout=5, phrase_limit=None, wake=False):
    """Mic se sunta hai, text return karta hai. Kuch na mile to None.
    wake=True matlab sirf wake word ka wait (GUI mein neela circle)."""
    events.set_state("waiting" if wake else "listening")
    try:
        with sr.Microphone() as source:
            recognizer.adjust_for_ambient_noise(source, duration=0.3)
            audio = recognizer.listen(source, timeout=timeout,
                                      phrase_time_limit=phrase_limit)
        text = recognizer.recognize_google(audio, language=config.LANGUAGE)
        logging.info(f"Heard: {text}")
        if not wake:
            events.emit("user", text)
        return text.lower()
    except (sr.WaitTimeoutError, sr.UnknownValueError):
        return None
    except sr.RequestError as e:
        logging.error(f"Internet/Google error: {e}")
        return None


def ask(key, lang, *args):
    """Sawaal puchho aur turant jawab suno (bina wake word ke)."""
    reply(key, lang, *args)
    logging.info("Waiting for answer...")
    return listen(timeout=6)