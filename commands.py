# ===== 1. Imports =====
import re
import time
import threading
import webbrowser
import urllib.parse

import config
import weather
import musiclibrary
import database as db
import events
from speech import speak, reply, ask
from brain import ask_ai
from system_commands import SYSTEM_HANDLERS


# ===== 2. Language helper =====
def detect_language(command):
    words = command.split()
    return "hi" if any(w in config.HINDI_WORDS for w in words) else "en"


# ===== 3. Handlers =====

# ---- Reminder (database mein save hota hai) ----
TIME_UNITS = {"second": 1, "sec": 1, "minute": 60, "min": 60,
              "hour": 3600, "ghanta": 3600, "ghante": 3600}
TIME_PATTERN = r"(\d+)\s*(seconds?|secs?|minutes?|mins?|hours?|ghanta|ghante)"
REMINDER_WORDS = ["remind", "yaad", "yad", "alarm", "timer"]
FILLER_WORDS = ["remind", "me", "in", "to", "after", "yaad", "yad", "dilana", "dila",
                "do", "dena", "baad", "bad", "ki", "ke", "mujhe", "please",
                "find", "set", "a", "for", "timer", "alarm", "reminder"]


def parse_time(text, allow_bare_number):
    """Text se time nikalo. Return: (seconds, label, matched_text) ya None."""
    match = re.search(TIME_PATTERN, text)
    if match:
        amount = int(match.group(1))
        unit = match.group(2).rstrip("s")          # "minutes" -> "minute"
        return amount * TIME_UNITS[unit], f"{amount} {unit}", match.group(0)

    # "after 1" -> Google ne unit kaat diya, minute maan lo
    if allow_bare_number:
        match = re.search(r"\b(\d+)\b", text)
        if match:
            amount = int(match.group(1))
            return amount * 60, f"{amount} minute", match.group(0)
    return None


def fire_reminder(reminder_id, task, lang):
    reply("reminder_alert", lang, task)
    db.mark_reminder_done(reminder_id)


def schedule_reminder(reminder_id, task, lang, seconds):
    timer = threading.Timer(seconds, fire_reminder, args=(reminder_id, task, lang))
    timer.daemon = True
    timer.start()


def load_pending_reminders():
    """Program start hone par purane reminders database se wapas laao."""
    now = time.time()
    for reminder_id, task, lang, due_at in db.get_pending_reminders():
        if due_at <= now:
            reply("reminder_missed", lang, task)
            db.mark_reminder_done(reminder_id)
        else:
            schedule_reminder(reminder_id, task, lang, due_at - now)


def set_reminder(command, lang):
    has_trigger = any(w in command.split() for w in REMINDER_WORDS)
    parsed = parse_time(command, allow_bare_number=has_trigger)

    if not parsed and not has_trigger:
        return False

    # "remind me to drink water" -> time nahi bataya, puchho aur turant suno
    if not parsed:
        answer = ask("reminder_unclear", lang)
        if answer:
            command = f"{command} {answer}"
            parsed = parse_time(command, allow_bare_number=True)
        if not parsed:
            reply("not_understood", lang)
            return True

    seconds, label, matched = parsed
    rest = command.replace(matched, "")
    task = " ".join(w for w in rest.split()
                    if w not in FILLER_WORDS and not w.isdigit())
    if not task:
        task = "your reminder" if lang == "en" else "aapka reminder"

    reminder_id = db.add_reminder(task, lang, time.time() + seconds)
    schedule_reminder(reminder_id, task, lang, seconds)

    reply("reminder_set", lang, label)
    return True


# ---- To-do list ----
ADD_WORDS = ["add", "daalo", "dalo", "jodo", "likho"]
REMOVE_WORDS = ["remove", "delete", "hatao", "done", "complete"]
CLEAR_WORDS = ["clear", "saaf", "khali"]
TODO_FILLER = ADD_WORDS + REMOVE_WORDS + [
    "to", "my", "list", "todo", "mein", "me", "meri", "mera", "karo", "kar",
    "do", "in", "the", "from", "please", "se", "is", "on"]


def manage_todo(command, lang):
    words = command.split()
    if "list" not in words and "todo" not in words:
        return False

    task = " ".join(w for w in words if w not in TODO_FILLER)

    if any(w in words for w in CLEAR_WORDS):
        db.clear_todos()
        reply("todo_cleared", lang)

    elif any(w in words for w in ADD_WORDS):
        if not task:
            task = ask("todo_unclear", lang)
        if task:
            db.add_todo(task)
            reply("todo_added", lang, task)

    elif any(w in words for w in REMOVE_WORDS):
        if not task:
            task = ask("todo_unclear", lang)
        if task:
            if db.remove_todo(task):
                reply("todo_removed", lang, task)
            else:
                reply("todo_not_found", lang, task)

    else:   # baaki sab: list padh ke sunao
        todos = db.get_todos()
        if not todos:
            reply("todo_empty", lang)
        else:
            reply("todo_list", lang, len(todos), ", ".join(todos))
    return True


# ---- Music ----
MUSIC_WORDS = ["play", "bajao", "chalao", "gaana", "gana", "song", "music"]


def play_music(command, lang):
    words = command.split()
    if not any(w in MUSIC_WORDS for w in words):
        return False

    song = " ".join(w for w in words if w not in MUSIC_WORDS).strip()
    if not song:
        song = ask("which_song", lang)      # turant gaane ka naam suno
        if not song:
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
HANDLERS = [set_reminder, manage_todo, *SYSTEM_HANDLERS,
            play_music, open_website, tell_weather]


# ===== 5. Main function =====
def process_command(command):
    events.set_state("thinking")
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