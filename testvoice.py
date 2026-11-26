import weather
import pyttsx3

engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

print("Testing Weather...")

result = weather.getWeather("Indore")

print(result)

print("Testing Voice...")

speak("Hello! The weather in Indore is " + result)

print("Test completed!")