# ===== 1. Imports =====
import re
import threading
import webbrowser
import urllib.parse

import config
import weather
import musiclibrary
from speech import speak, reply
from brain import ask_ai
from system_commands import SYSTEM_HANDLERS


# ===== 2. Language helper =====
def detect_language(command):
    words = command.split()
    return "hi" if any(w in config.HINDI_WORDS for w in words) else "en"


# ===== 3. Handlers =====

# ---- Reminder ----
TIME_UNITS = {"second": 1, "sec": 1, "minute": 60, "min": 60,
              "hour": 3600, "ghanta": 3600, "ghante": 3600}
REMINDER_WORDS = ["remind", "yaad", "yad", "alarm", "timer"]
FILLER_WORDS = ["remind", "me", "in", "to", "after", "yaad", "yad", "dilana", "dila",
                "do", "dena", "baad", "bad", "ki", "ke", "mujhe", "please",
                "find", "set", "a", "for", "timer", "alarm", "reminder"]


def set_reminder(command, lang):
    match = re.search(r"(\d+)\s*(seconds?|secs?|minutes?|mins?|hours?|ghanta|ghante)",
                      command)
    has_trigger = any(w in command.split() for w in REMINDER_WORDS)

    # Na time mila, na reminder wala shabd -> ye reminder nahi hai
    if not match and not has_trigger:
        return False

    # "remind me" bola par time nahi bataya
    if not match:
        reply("reminder_unclear", lang)
        return True

    amount = int(match.group(1))
    unit = match.group(2).rstrip("s")          # "minutes" -> "minute"
    seconds = amount * TIME_UNITS[unit]

    # Time aur filler words hata do, jo bacha wahi reminder ka kaam hai
    rest = command.replace(match.group(0), "")
    task = " ".join(w for w in rest.split() if w not in FILLER_WORDS)
    if not task:
        task = "your reminder" if lang == "en" else "aapka reminder"

    # Background timer: Jarvis baaki kaam karta rahega
    timer = threading.Timer(seconds, reply, args=("reminder_alert", lang, task))
    timer.daemon = True
    timer.start()

    reply("reminder_set", lang, f"{amount} {unit}")
    return True


# ---- Music ----
MUSIC_WORDS = ["play", "bajao", "chalao", "gaana", "gana", "song", "music"]


def play_music(command, lang):
    words = command.split()
    if not any(w in MUSIC_WORDS for w in words):
        return False

    song = " ".join(w for w in words if w not in MUSIC_WORDS).strip()
    if not song:
        reply("which_song", lang)
        return True

    for name, link in musiclibrary.music.items():
        if name in song:
            reply("playing", lang, name)
            webbrowser.open(link)
            return True

    reply("searching", lang, song)
    query = urllib.parse.quote(song)
    webbrowser.open(f"https://www.youtube.com/results?search_query={query}")
    return True


# ---- Websites ----
def open_website(command, lang):
    for name, url in config.WEBSITES.items():
        if name in command:
            reply("opening", lang, name)
            webbrowser.open(url)
            return True
    return False


# ---- Weather ----
def tell_weather(command, lang):
    if any(word in command for word in config.WEATHER_KEYWORDS):
        speak(weather.getWeather(config.CITY))
        return True
    return False


# ===== 4. Handler list (order matter karta hai) =====
# Reminder sabse pehle, phir system commands (taaki "notepad chalao"
# music na samjha jaaye), phir baaki
HANDLERS = [set_reminder, *SYSTEM_HANDLERS, play_music, open_website, tell_weather]


# ===== 5. Main function =====
def process_command(command):
    lang = detect_language(command)
    for handler in HANDLERS:
        if handler(command, lang):
            return

    # Koi handler match nahi hua -> AI se puchho
    answer = ask_ai(command)
    if answer:
        speak(answer)
    else:
        reply("ai_busy", lang)