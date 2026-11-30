import logging
import config
from speech import speak, listen
from commands import process_command

logging.basicConfig(level=logging.INFO,
                    format="%(asctime)s - %(levelname)s - %(message)s")


def main():
    speak("Initializing Jarvis")
    while True:
        logging.info("Waiting for wake word...")
        word = listen(timeout=5, phrase_limit=3)

        if word and config.WAKE_WORD in word:
            speak("Yes, how can I help you?")
            command = listen(timeout=6)
            if command:
                process_command(command)
            else:
                speak("I didn't hear anything")


if __name__ == "__main__":
    main()
    