import speech_recognition as sr
import webbrowser
import pyttsx3
import musiclibrary
import weather

recognizer = sr.Recognizer()
engine = pyttsx3.init()


def speak(text):
    engine.say(text)
    engine.runAndWait()


def processCommand(c):
    print("Processing:", c)

    if "google" in c.lower():
        speak("Opening Google")
        webbrowser.open("https://google.com")

    elif "youtube" in c.lower():
        speak("Opening YouTube")
        webbrowser.open("https://youtube.com")

    elif "linkedin" in c.lower():
        speak("Opening LinkedIn")
        webbrowser.open("https://linkedin.com")

    elif "weather" in c.lower() or "vedar" in c.lower() or "mausam" in c.lower():
        result = weather.getWeather("Indore")
        speak(result)

    else:
        speak("Sorry, I did not understand the command")


if __name__ == "__main__":

    speak("Initializing Jarvis")

    while True:
        try:
            with sr.Microphone() as source:
                print("Waiting for wake word...")
                audio = recognizer.listen(
                    source,
                    timeout=5,
                    phrase_time_limit=3
                )

            word = recognizer.recognize_google(audio)
            print("You said:", word)

            if word.lower() == "jarvis":

                speak("Yes, how can I help you?")

                with sr.Microphone() as source:
                    print("Listening for command...")
                    audio = recognizer.listen(source)

                command = recognizer.recognize_google(audio)
                print("Command:", command)

                processCommand(command)

        except sr.WaitTimeoutError:
            continue

        except sr.UnknownValueError:
            print("Could not understand audio")

        except Exception as e:
            print("Error:", e)