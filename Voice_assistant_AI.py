import random
from turtle import color
from termcolor import colored
import pyttsx3
import speech_recognition as sr
import smtplib
import datetime
import time
import webbrowser 
import os 

import wikipedia
import requests
os.system('cls')
print(colored("---------------------JASON---------------------","red", attrs=['reverse', 'blink'])) 
r = sr.Recognizer()
engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)
assis="JASON"
def say(text):
    engine.say(text)
    engine.runAndWait()
    
def wishMe():
    hour = int(datetime.datetime.now().hour)
    if hour>=0 and hour<12:
        print(colored(f"\n{assis}: Good Morning Sir!","red"))
        say("Good Morning Sir!")

    elif hour>=12 and hour<18:
        print(colored(f"\n{assis}: Good Afternoon Sir!", "red"))   
        say("Good Afternoon Sir!")   
    
    else:
        print(colored(f"\n{assis}: Good Evening Sir!", "red")) 
        say("Good Evening Sir!") 
    welc=[f"I am {assis}, Whats the order sir ", f"I am {assis}, How may I help you sir ", f"{assis} here, How can I help you sir ", f"Its {assis}, how may I help you "]
    welco=random.choice(welc)
    print(colored(welco,"red"))
    say(welco)
    
def said():
    r = sr.Recognizer()

    with sr.Microphone() as source:
        print(colored("\nListening...", "yellow"))
        r.pause_threshold = 1
        r.adjust_for_ambient_noise(source)
        audio = r.listen(source)    
    try:
        print(colored("Recognizing...\n","yellow"))
        query= r.recognize_google(audio,language= 'en-in')
        query=query.lower()
        print(colored(f"You: {query}\n", "green"))
    except Exception as e:
        dng=["Sorry! Did not Get.", "Sorry! I was not able to understand", "Sorry! I coud not recognize what you said"]
        dnge=random.choice(dng)
        print(colored(dnge, "red"))
        say(dnge)
        return "False"
    return query

def sendEmail(to, content):
    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
        smtp.login('devtest777.2@gmail.com', 'nlxecrvyacxddwoc')
        smtp.sendmail('devtest777.2@gmail.com', to, content)
        smtp.close()

if __name__ == "__main__" :
    wishMe()
    while 1:
        query=said()
        if "who are you" in query:
            print(colored(f"{assis}: I am {assis}. Made by Some brilliant people","red"))
            say(f"I am {assis}. Made by Some brilliant people")
        
        elif "how are you" in query:
            print(colored(f"{assis}: I am Fine"))
            say(f"I am Fine.") 
      
        elif "your age" in query:
            print(colored(f"{assis}: My age.......", "red"))
            say("My age.......")
            print(colored(f"{assis}: Even I do not know", "red"))
            say("Even I do not know")
            print(colored(f"{assis}: My parents never told me", "red"))
            say("My parents never told me")
        
        elif "old {and} you" in query:
            print(colored(f"{assis}: My age.......", "red"))
            say("My age.......")
            print(colored(f"{assis}: Even I do not know", "red"))
            say("Even I do not know")
            print(colored(f"{assis}: My parents never told me", "red"))
            say("My parents never told me")

        elif "weather" in query:
             
            api_key = "Api key"
            base_url = "http://api.openweathermap.org / data / 2.5 / weather?"
            say(" City name ")
            print("City name : ")
            city_name = said()
            complete_url = base_url + "appid =" + api_key + "&q =" + city_name
            response = requests.get(complete_url)
            x = response.json()
             
            if x["code"] != "404":
                y = x["main"]
                current_temperature = y["temp"]
                current_pressure = y["pressure"]
                current_humidiy = y["humidity"]
                z = x["weather"]
                weather_description = z[0]["description"]
                print(" Temperature (in kelvin unit) = " +str(current_temperature)+"\n atmospheric pressure (in hPa unit) ="+str(current_pressure) +"\n humidity (in percentage) = " +str(current_humidiy) +"\n description = " +str(weather_description))
             
            else:
                say(" City Not Found ")
        
        elif " who created you" in query:
            print(colored(f"{assis}: These legends have created me:- ","red"))
            say("These legends have created me")
            print(colored( " \nVansh Singh, \nAditya Rai, \nGaurav, \nAryaveer","red", attrs=['reverse', 'blink']))
            say(" \nVansh Singh, \nAditya Rai, \nGaurav, \nAryaveer")

        elif "who made you" in query:
            print(colored(f"{assis}: These legends have created me:- ","red"))
            say("These legends have created me")
            print(colored( "\nVansh Singh, \nAditya Rai, \nGaurav, \nAryaveer ","red", attrs=['reverse', 'blink']))
            say("\nVansh Singh, \nAditya Rai, \nGaurav, \nAryaveer \n")
            
        elif 'time' in query:
            Time = datetime.datetime.now().strftime("%I:%M %p")    
            print(colored(f"{assis}: Sir, the time is {Time}", "red"))
            say(f"Sir, the time is {Time}")
            
           
        elif 'stop ' in query:\
            say("OK")

        if 'wikipedia' in query:
            say('Searching Wikipedia...')
            query = query.replace("wikipedia", "")
            results = wikipedia.summary(query, sentences = 3)
            say("According to Wikipedia")
            print(results)
            say(results)   
        
        elif 'open youtube' in query:
            webbrowser.open("youtube.com")
           
        elif 'song' in query :
            webbrowser.open('https://www.youtube.com/watch?v=RLhuPD2ASKE&list=RDGMEM916WJxafRUGgOvd6dVJkeQVMRLhuPD2ASKE&start_radio=1')
        
        elif 'play punjabi' in query:
            webbrowser.open('https://music.youtube.com/watch?v=xR3V5Ow2dTI&list=OLAK5uy_nOTRFq9HvAesQt5qzndEvHGaen1g0-504')
        
        elif 'play rick roll on youtube' in query:
            webbrowser.open("https://www.youtube.com/watch?v=dQw4w9WgXcQ")

        elif 'open google' in query:
            webbrowser.open("google.com")
        elif 'open lms' in query:
            webbrowser.open("lms.cuchd.in//")

        elif 'open firefox' in query:
            webbrowser.open("firefox.com") 

        elif 'open spotify' in query:
            webbrowser.open("spotify.com") 

        elif 'open github' in query:
            webbrowser.open("github.com") 

        elif 'open instagram' in query:
            webbrowser.open("instagram.com") 

        elif 'open facebook' in query:
            webbrowser.open("facebook.com") 

        elif 'open tiktok' in query:
            webbrowser.open("tiktok.com") 

        elif 'open poki' in query:
           webbrowser.open("https://poki.com/en/shooting")
        

        elif 'open geeksforgeeks' in query:
            webbrowser.open("geekforgeeks.org")

        elif 'open vs code' in query:
            codePath = "C:\\Users\\Shiv\\AppData\\Local\\Programs\\Microsoft VS Code\\Code.exe"
            os.startfile(codePath)

        elif 'open amazon' in query:
            webbrowser.open("amazon.in") 

        elif 'open flipkart' in query:
            webbrowser.open("flipkart.in")
        elif 'open google collab' in query:
            webbrowser.open("https://colab.research.google.com/drive/1xnXGwiEqnQdTBm7ZYGCC-k1j7ITl-F6X")
           
        
        elif 'email' in query:
            try:
                print(colored(f"{assis}: Whom should I mail to?","red"))
                say("Whom should I mail to?")
                to = said()
                print(colored(f"{assis}: What should I say?", "red"))
                say("What should I say?")
                content = said()
                to = "youremail@gmail.com"    
                print(colored(f"{assis}: Email has been sent!", "red"))
                sendEmail(to, content)
            except Exception as e:
                print(e)
                print(colored(f"{assis}: Sorry sir. I was not able to send that email", "red"))
                say("Sorry sir. I was not able to send that email")
        
        elif 'mail' in query:
            try:
                print(colored(f"{assis}: Whom should I mail to?","red"))
                say("Whom should I mail to?")
                to = said()
                print(colored(f"{assis}: What should I say?", "red"))
                say("What should I say?")
                content = said()   
                print(colored(f"{assis}: Email has been sent!", "red"))
                sendEmail(to, content)
            except Exception as e:
                print(e)
                print(colored(f"{assis}: Sorry sir. I was not able to send that email", "red"))
                say("Sorry sir. I was not able to send that email")
                
    
         