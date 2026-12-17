import speech_recognition as sr
import webbrowser 
import pyttsx3
import musicLibrary
import requests
import os
from openai import OpenAI

ai_client = OpenAI(
    api_key=os.getenv("key_QR4k71UyQTXV46zd")
)

# pip install pocketsphinix

recognisizer = sr.Recognizer()
engine = pyttsx3.init()
newapi = "7b7233334b974314892710f7d6aa196c"

def speak(text):
    engine.say(text)
    engine.runAndWait()


def aiprocess(command):

    try:
        completion = ai_client.chat.completions.create(
            model="gpt-6.3-astra",
            messages=[
                {
                    "role": "system",
                    "content": "You are Jarvis, a helpful AI assistant."
                },
                {
                    "role": "user",
                    "content": command
                }
            ]
        )

        return completion.choices[0].message.content

    except Exception as e:
        print("Error:", e)
        return "Sorry, I am unable to answer right now."
 


def processcommand(c):
    if "open google" in c.lower():
        webbrowser.open("https://www.google.com")
    elif "open linkedin" in c.lower():
        webbrowser.open("https://www.linkedin.com")
    elif "open chrome" in c.lower():
        webbrowser.open("https://www.google.com/chrome/")
    elif "open youtube" in c.lower():
        webbrowser.open("https://www.youtube.com/")
    elif c.lower().startswith("play"):
        song = c.lower().split(" ")[1]
        link = musicLibrary.music[song]
        webbrowser.open(link)
    elif "news" in c.lower():
        r = requests.get(f"https://newsapi.org/v2/top-headlines?country=in&apiKey={newapi}")
        if r.status_code == 200:
            data = r.json()
            articles = data.get('articles', [])
            for article in articles:
                print(article["title"])
                speak(article["title"])


    else:
       #let openAi handle the request
       output = aiprocess(c)
       speak(output)
       


if __name__ == "__main__":
    speak("initializing jarvis....")
    while True:
        # listen foe the wake word "jarvis" 
        # obtain audio from the microphone
        r = sr.Recognizer()
        

        # recognize speech using Google Speech Recognition
        print("Recognizing....")
        try:
            with sr.Microphone() as source:
                print("listening....")
                audio = r.listen(source, timeout=2, phrase_time_limit=1)
            word = r.recognize_google(audio)
            if word.lower() == "jarvis":
                speak("yaa....")
                
                #listen for the command
                with sr.Microphone() as source:
                    print("Jarvis active....")
                    audio = r.listen(source)
                    command = r.recognize_google(audio)

                    processcommand(command)

        except Exception as e:
            print("Error; {0}".format(e))
         