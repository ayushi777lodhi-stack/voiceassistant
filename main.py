import os
os.environ["PATH"] += ":/opt/homebrew/bin"
import speech_recognition as sr
import webbrowser
import pyttsx3
import music
import datetime
import json
import pyautogui
import time
import pyperclip, pywhatkit
reco=sr.Recognizer()
engine=pyttsx3.init()
memory={}
try:
       with open("memory.json","r") as f:
              memory=json.load(f)
except:
       memory={}

def sendwpmsg(name,msg):
       os.system("open -a 'WhatsApp'")
       time.sleep(10)
       pyautogui.click(1006,1046)
       pyperclip.copy(name)
       pyautogui.hotkey("command","v")
       time.sleep(2)
       pyautogui.press("enter")
       
       pyautogui.click(1020,214)

     
       pyperclip.copy(msg)
       pyautogui.hotkey("command","v")
       pyautogui.press("enter")

       

def save_memory():
       with open("memory.json","w") as f:
              json.dump(memory,f)
def speak(text):
        os.system(f'say "{text}"')
def processCommand(c):
       if "open google" in c.lower():
             speak("opening google")
             webbrowser.open("https://google.com")
             
       elif "open youtube" in c.lower():
             speak("opening youtube")
             webbrowser.open("https://youtube.com")
             
       elif c.lower().startswith("play"):
              song=c.replace("play","").strip()
              link=music.mus.get(song)
              if link:
                     speak("playing song from your favourites")
                     webbrowser.open(link)
              else:
                     speak("playing song")
                     pywhatkit.playonyt(song)

              

       elif "search" in c.lower():
              query=c.replace("search","").strip()
              webbrowser.open(f"https://www.google.com/search?q={query}")

        
       elif "remember" in c.lower():
              info=c.replace("remember","").strip()
              memory.setdefault("notes",[]).append(info)
              save_memory()
              speak("got it")

       elif "our secret" in c.lower():
              notes=memory.get("notes",[])
              if notes:
                speak( " ,".join(notes))
              else:
                speak("we've no secrets yet")

       elif "open chrome" in c.lower():
              os.system("open -a 'Google Chrome'")

       elif "open messages" in c.lower():
              os.system("open -a 'WhatsApp'")               


       elif "time" in c.lower():
                t = datetime.datetime.now().strftime("%H:%M")
                speak(f"The time is {t}")

       elif "date" in c.lower():
                d = datetime.datetime.now().strftime("%B %d")
                speak(f"date is {d}")

       elif "message" in c.lower() or "reply" in c.lower():
              parts=c.split(" ")
              name=parts[1]
              msg=" ".join(parts[2:])
              sendwpmsg(name,msg)
              
          
             
if __name__ == "__main__":
        speak("intiating yay")
        with sr.Microphone() as source:
               reco.adjust_for_ambient_noise(source)
               while True:
                
                        try:
                        
                                print("listening...")
                           
                                audio=reco.listen(source,timeout=3,phrase_time_limit=5)
                                print("recoginizziing")
                                command=reco.recognize_google(audio)
                                print(command)
                                if "roxy" in command.lower():
                                        speak("hi beautiful")
                   
                                        print("listening...")
                              
                                        audio=reco.listen(source,timeout=3,phrase_time_limit=5)
                                        print("recoginizziing")
                                        command=reco.recognize_google(audio)
                                if "stop" in command.lower():
                                       speak("bye")
                                       break
                                processCommand(command)
                        except sr.UnknownValueError:
                                print("couldnt understand sorry")
                        except sr.RequestError as e:
                                print("error {0}".format(e))
                        


