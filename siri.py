import speech_recognition as sr
import pyttsx3
import datetime


engine = pyttsx3.init()


def speak(text):
    engine.say(text)
    engine.runAndWait()


def listen():
    r = sr.Recognizer()

    with sr.Microphone() as source:
        print("Listening…")
        r.adjust_for_ambient_noise(source)  # Helps reduce noise
        audio = r.listen(source)

    try:
        command = r.recognize_google(audio)
        return command.lower()
    except sr.UnknownValueError:
        return "I didn't hear that"
    except sr.RequestError:
        return "Speech service error"


def respond(command):
    if "hey siri" in command:
        speak("Hi, how can I help you?")

    elif "time" in command:
        time = datetime.datetime.now().strftime("%H:%M")
        speak(f"The time is {time}")

    elif "your name" in command:
        speak("I am your Ian Kamuta Mutisya")

    else:
        speak("My intelligence has not reached the level of knowing that.")


while True:
    command = listen()
    print("You said:", command)
    respond(command)
