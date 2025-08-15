import pyttsx3
import speech_recognition as sr
import datetime
import wikipedia
import random
import webbrowser
import os
import smtplib

engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
print(voices[1].id)
engine.setProperty('voice', voices[1].id)

def speak(audio):
    engine.say(audio) 
    engine.runAndWait() #Without this command, speech will not be audible to us.

def wishme():
    hour = int(datetime.datetime.now().hour)
    if hour>=0 and hour<12:
        speak ("Good Morining!")

    elif hour>=12 and hour<18:
        speak ("Good Afternoon!")

    else:
        speak ("Good Evening!")

    speak("hey how may i help you")



def takeCommand():
   #It takes microphone input from the user and returns string output
 
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        audio = r.listen(source)

    try:
        print("Recognizing...")    
        query = r.recognize_google(audio, language='en-in') #Using google for voice recognition.
        print(f"User said: {query}\n")  #User query will be printed.

    except Exception as e:
        # print(e)    
        print("Say that again please...")   #Say that again will be printed in case of improper voice 
        return "None" #None string will be returned
    return query


if __name__ == "__main__":
    wishme()
    while True:
    # if 1:
        query = takeCommand().lower()

        # Logic for executing tasks based on query
        if 'wikipedia' in query:  #if wikipedia found in the query then this block will be executed
            speak('Searching Wikipedia...')
            query = query.replace("wikipedia", "")
            results = wikipedia.summary(query, sentences=2) 
            speak("According to Wikipedia")
            print(results)
            speak(results)
        elif 'hello' in query or 'hi' in query:
            wishme()

        elif 'how are you' in query:
            speak("Yeah I'm Fine. How You Doing!")

        elif 'do you love me' in query:
            speak("yes i really love you my bestie")

        elif 'tell my friends name' in query:
            speak("divya, saurabh and paras ")

        elif 'tell me about pixie' in query:
            speak("i am very inocent girl. i am my mummas queen. i am taykando blackbelt.yes i am magical girl.i am your bestfriend omya ") 

        elif 'who are you' in query:
            speak("I am Pixie — your bestfriend you know right.")

        elif 'open youtube' in query:
            webbrowser.open("youtube.com") 

        elif 'open google' in query:
            webbrowser.open("google.com") 

        elif 'play music' in query:
            music_dir = 'D:\pixie personal assistant\songs'
            songs = os.listdir(music_dir)
            print(songs)    
            os.startfile(os.path.join(music_dir, songs[0]))   
        elif 'close media player' in query or 'stop music' in query:
            speak("Closing your media player now.")
            os.system("taskkill /f /im wmplayer.exe")  # Windows Media Player
            os.system("taskkill /f /im vlc.exe")       # VLC Media Player
            os.system("taskkill /f /im spotify.exe")   # Spotify
            os.system("taskkill /f /im iTunes.exe")    # iTunes

        elif 'time' in query:
            strTime = datetime.datetime.now().strftime("%H:%M:%S")    
            speak(f"Sir, the time is {strTime}")

        elif 'close youtube' in query:
            speak("Closing YouTube, sir.")
            os.system("taskkill /f /im msedge.exe")  # Or use brave.exe, msedge.exe, firefox.exe depending on browser
            os.system("taskkill /f /im chrome.exe")  # Or use brave.exe, msedge.exe, firefox.exe depending on browser
        elif 'close google' in query:
            speak("Closing YouTube, sir.")
            os.system("taskkill /f /im msedge.exe")  # Or use brave.exe, msedge.exe, firefox.exe depending on browser
            os.system("taskkill /f /im chrome.exe")  # Or use brave.exe, msedge.exe, firefox.exe depending on browser
        elif 'search' in query:
            speak("Searching the web...")
            try:
                query = query.replace("search", "")
                results = wikipedia.summary(query, sentences=1)
                speak("Also, here’s a quick bite from Wikipedia:")
                print(query)
                speak(results)
            except:
                speak("I’ve launched Google, but couldn’t fetch a Wiki summary.")
        elif 'stop' in query or 'quit' in query or 'exit' in query:
            speak("Shutting down Pixie. Until next time, stay brilliant!")
            exit() 