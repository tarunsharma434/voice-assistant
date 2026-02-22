import pyttsx3
import speech_recognition as sr
import webbrowser
import datetime
import pyjokes
import time
import pyautogui
import os
import cv2
import wikipedia
from requests import get
import pywhatkit as kit  # for direct YouTube playback

# ---------- TEXT TO SPEECH ----------
def speechtxt(x):
    engine = pyttsx3.init()
    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[0].id)   # 0 = male, 1 = female (if available)
    engine.setProperty('rate', 170)
    engine.say(x)
    engine.runAndWait()

# ---------- IMPROVED SPEECH TO TEXT ----------
recognizer = sr.Recognizer()

def sptext():
    with sr.Microphone() as source:
        print("\nListening...")
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        recognizer.pause_threshold = 1.3
        recognizer.energy_threshold = 300

        try:
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=7)
            print("Recognizing...")
            text = recognizer.recognize_google(audio, language="en-in")
            print(f"You said: {text}")
            return text.lower()

        except sr.WaitTimeoutError:
            print("⚠ Timeout! Speak faster")
            return ""

        except sr.UnknownValueError:
            print("⚠ Could not understand")
            return ""

        except sr.RequestError:
            print("⚠ Network issue")
            return ""

# ---------- MAIN PROGRAM ----------
def wishme():
    hour = datetime.datetime.now().hour
    if 0 <= hour < 12:
        speechtxt("Good Morning SIR!")
        print("Good Morning SIR!")
    elif 12 <= hour < 18:
        speechtxt("Good Afternoon SIR!")
        print("Good Afternoon SIR!")
    else:
        speechtxt("Good Evening SIR!")
        print("Good Evening SIR!")
def main():
    speechtxt("Max Here what we gonna do today")
    print("Max Here what we gonna do today")
    while True:
        text = sptext()

        if text == "":
            continue
        if "open notepad" in text:
            path = "C:\\Windows\\notepad.exe"
            speechtxt("Opening Notepad") 
            os.startfile(path)

        if "time" in text:
            time_now = datetime.datetime.now().strftime("%I:%M %p")
            speechtxt(f"The current time is {time_now}")
        
        elif "date" in text:
            date_today = datetime.date.today().strftime("%B %d, %Y")
            speechtxt(f"Today's date is {date_today}")
        
        elif "open google" in text:
            speechtxt("What should I search on Google?")
            search = sptext().lower()
            webbrowser.open(f"{search}")
        
        
        elif "open camera" in text:
            speechtxt("Opening Camera")
            cap = cv2.VideoCapture(0)
            while True:
                ret, frame = cap.read()
                cv2.imshow('Camera', frame)
                if cv2.waitKey(1) & 0xFF == ord('q'):
                    break
            cap.release()
            cv2.destroyAllWindows()
        
        elif "open youtube" in text:
            speechtxt("Opening YouTube")
            webbrowser.open("https://www.youtube.com")

        elif "play" in text and "youtube" in text:
            search = text.replace("play", "").replace("on youtube", "").strip()
            speechtxt(f"Playing {search} on YouTube")
            kit.playonyt(search)  # directly plays first video result

        elif "open cmd" in text:
            os.system("start cmd")
            speechtxt("Opening Command Prompt")

        elif "pause" in text or "resume" in text:
            pyautogui.press("space")
            speechtxt("Toggled pause/resume on YouTube")
        elif "ip address" in text:
            ip = get('https://api64.ipify.org').text
            print(f"Your IP address is {ip}")
            speechtxt(f"Your IP address is {ip}")

        elif "wikipedia" in text:
            speechtxt("Searching Wikipedia...")
            query = text.replace("wikipedia", "").strip()
            results = wikipedia.summary(query, sentences=3)
            print(results)
            speechtxt(results)   
        
        elif "open instagram" in text:
            speechtxt("Opening Instagram")
            webbrowser.open("https://www.instagram.com")
        
        elif "theme song" in text:
            speechtxt("Playing theme song")
            webbrowser.open("https://www.youtube.com/watch?v=IyR25B-IGyg")
        
        elif "joke" in text:
            joke = pyjokes.get_joke()
            print(joke)
            speechtxt(joke)
            
        elif "send message" in text:
            speechtxt("What is the message?")
            message = sptext()
            speechtxt("To whom should I send the message? Please provide the number with country code.")
            number = sptext()
            speechtxt(f"Sending message to {number}")
            kit.sendwhatmsg_instantly(f"{number}", f"{message}", wait_time=30, tab_close=True, close_time=3)

        elif "your name" in text:
            speechtxt("I am your virtual assistant Max.")
        
        elif"hello max" in text:
            speechtxt("Hello Sir.")
            
        
        elif "stop" in text or "exit" in text or "quit" in text:
            speechtxt("Goodbye sir! Have a nice day.")
            break
            
        else:
            speechtxt("say it again please.")
        time.sleep(0.5)
    speechtxt("Sir , do you want somthing else.")

# ---------- START ----------
if __name__ == "__main__":
    wishme()
    main()