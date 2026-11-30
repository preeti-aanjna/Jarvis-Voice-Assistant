# ===== Imports =====
import webbrowser
import urllib.parse

import config

import weather
import musiclibrary
from speech import speak


# ===== Language helpers =====
def detect_language(command):
    words = command.split()
    return "hi" if any(w in config.HINDI_WORDS for w in words) else "en"


def reply(key, lang, *args):
    text = config.RESPONSES[key][lang].format(*args)
    speak(text)


# ===== Handlers =====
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


def open_website(command, lang):
    for name, url in config.WEBSITES.items():
        if name in command:
            reply("opening", lang, name)
            webbrowser.open(url)
            return True
    return False


def tell_weather(command, lang):
    if any(word in command for word in config.WEATHER_KEYWORDS):
        speak(weather.getWeather(config.CITY))
        return True
    return False


# ===== Handler list =====
HANDLERS = [play_music, open_website, tell_weather]


# ===== Main =====
def process_command(command):
    lang = detect_language(command)
    for handler in HANDLERS:
        if handler(command, lang):
            return
    reply("not_understood", lang)