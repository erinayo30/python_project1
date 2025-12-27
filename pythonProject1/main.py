import speech_recognition as sr
from selenium import webdriver

class voice:
    def __init__(self):
        self.recognizer= sr.Recognizer()
        self.listenOnMic()

    def listenOnMic(self):
        while True:
            try:
                with sr.Microphone() as source:
                    self.recognizer.adjust_for_ambient_noise(source)
                    audio = self.recognizer.listen(source)
                command = self.recognizer.recognize_google(audio).lower()
                print(command)

                if "search" in command:
                    driver= webdriver.Chrome()
                    driver.get("https://www.google.com")
                print(command)
            except sr.UnknownValueError:
                print("Could not understand audio")
            except Exception as e:
                print(e)
listener = voice()