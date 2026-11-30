import logging
import pyttsx3
import speech_recognition as sr
import config

recognizer = sr.Recognizer()


def speak(text):
    logging.info(f"Jarvis: {text}")
    try:
        engine = pyttsx3.init()
        engine.say(text)
        engine.runAndWait()
        engine.stop()
        del engine
    except Exception as e:
        logging.error(f"Voice error: {e}")


def listen(timeout=5, phrase_limit=None):
    """Mic se sunta hai, text return karta hai. Kuch na mile to None."""
    try:
        with sr.Microphone() as source:
            recognizer.adjust_for_ambient_noise(source, duration=0.3)
            audio = recognizer.listen(source, timeout=timeout,
                                      phrase_time_limit=phrase_limit)
        text = recognizer.recognize_google(audio, language=config.LANGUAGE)
        logging.info(f"Heard: {text}")
        return text.lower()
    except (sr.WaitTimeoutError, sr.UnknownValueError):
        return None
    except sr.RequestError as e:
        logging.error(f"Internet/Google error: {e}")
        return None