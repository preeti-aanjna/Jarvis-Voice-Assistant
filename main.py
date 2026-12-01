import logging

import config
from speech import speak, listen, reply
from commands import process_command, load_pending_reminders, detect_language

logging.basicConfig(level=logging.INFO,
                    format="%(asctime)s - %(levelname)s - %(message)s")


def is_stop(command):
    return any(w in command.split() for w in config.STOP_WORDS)


def conversation():
    """Ek baar 'Jarvis' bolo, phir lagatar commands do.
    Kuch der chup raho ya 'bas/stop' bolo to wapas wake word mode."""
    speak("Yes, how can I help you?")
    command = listen(timeout=6)

    while command:
        if is_stop(command):
            reply("goodbye", detect_language(command))
            return
        process_command(command)

        logging.info(f"Listening for next command ({config.FOLLOW_UP_SECONDS}s)...")
        command = listen(timeout=config.FOLLOW_UP_SECONDS)


def run_assistant():
    """Jarvis ka main loop. Terminal (main.py) aur GUI (gui.py) dono yahi chalate hain."""
    speak("Initializing Jarvis")
    load_pending_reminders()   # purane reminders database se wapas
    while True:
        logging.info("Waiting for wake word...")
        word = listen(timeout=5, phrase_limit=3, wake=True)

        if word and config.WAKE_WORD in word:
            conversation()


if __name__ == "__main__":
    run_assistant()