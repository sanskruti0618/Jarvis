import webbrowser
import speech_recognition as sr
import pyttsx3
import musicLibrary
import ollama
from datetime import datetime
import pyautogui
import time


r=sr.Recognizer()

def speak(text):
    try:
        print(f"Speaking: {text}")
        # Create fresh engine each time
        engine = pyttsx3.init()

        engine.setProperty("rate", 190)
        engine.setProperty("volume", 1.0)

        voices = engine.getProperty("voices")
        engine.setProperty("voice", voices[0].id)

        engine.say(str(text))
        engine.runAndWait()

        # release engine
        engine.stop()
        del engine

    except Exception as e:
        print("Speech Error:", e)

def listen_command():

    with sr.Microphone() as source:
        print("Listening...")
        r.adjust_for_ambient_noise(source, duration=0.5)
        audio = r.listen(
            source,
            timeout=5,
            phrase_time_limit=8
        )
    return r.recognize_google(audio)

# Ask Ollama
def ask_ollama(prompt):
    try:
        response = ollama.chat(
            model="llama3.2",
            messages=[
                {
                    "role": "system",
                    "content": """You are Jarvis.
                    Reply in 2–3 sentences.
                    Be conversational.
                    Do not use bullet points."""
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )
        return response["message"]["content"]
    except Exception as e:
        return f"Error talking to Ollama: {e}"


def processCommand(command):
    if "open google" in command.lower() or "start google" in command.lower():
        speak("Opening Google")
        webbrowser.open("https://www.google.com")

    elif "open youtube" in command.lower():
        speak("What would you like to search?")
        try:
            search = listen_command()
            print("Searching:", search)
            speak(f"Playing {search}")
            url = (
                "https://www.youtube.com/results?search_query="
                + search.replace(" ", "+")
            )
            webbrowser.open(url)
            # Wait for page load
            time.sleep(6)
            # Move cursor to first video
            pyautogui.moveTo(
                950,   # X
                650,   # Y
                duration=1
            )
            pyautogui.click()
        except Exception as e:
            print(e)
            speak("Sorry, something went wrong.")

    elif "open facebook" in command.lower() or "start facebook" in command.lower():
        speak("Opening Facebook")
        webbrowser.open("https://www.facebook.com")

    elif "open twitter" in command.lower() or "start twitter" in command.lower():
        speak("Opening Twitter")
        webbrowser.open("https://www.twitter.com")

    elif "open github" in command.lower() or "start github" in command.lower():
        speak("Opening GitHub")
        webbrowser.open("https://www.github.com")

    elif "open instagram" in command.lower() or "start instagram" in command.lower():
        speak("Opening Instagram")
        webbrowser.open("https://www.instagram.com")

    elif "open linkedin" in command.lower() or "start linkedin" in command.lower():
        speak("Opening LinkedIn")
        webbrowser.open("https://www.linkedin.com")

    elif "open spotify" in command.lower() or "start spotify" in command.lower():
        speak("Opening Spotify")
        webbrowser.open("https://www.spotify.com")
        

    # elif command.lower().startswith("play "):
    #     song= command.lower().split(" ")[1]
    #     link=musicLibrary.music.get(song.title())
    #     if link:
    #         speak(f"Playing {song.title()}")
    #         webbrowser.open(link)
    #     else:
    #         speak("Sorry, song not found in the library.")

    #Play any song on youtube if not found in library
    elif "play" in command.lower():
        song = command.lower().replace("play", "").strip()
        speak(f"Playing {song}")
        webbrowser.open(f"https://www.youtube.com/results?search_query={song}")
        time.sleep(6)
            # Move cursor to first video
        pyautogui.moveTo(
                950,   # X
                650,   # Y
                duration=1
            )
        pyautogui.click()

    elif "time" in command.lower():
        current = datetime.now().strftime("%I:%M %p")
        speak(f"It is {current}")

    else:
        speak("Thinking")
        reply = ask_ollama(command)
        print("Jarvis:", reply)
        speak(reply)


if __name__ == "__main__":
    print("Intializing Jarvis, your virtual assistant.")
    speak("Intializing Jarvis, your virtual assistant.")
    while True:
        try:
            # Wake word
            with sr.Microphone() as source:
                print("Listening...")
                r.adjust_for_ambient_noise(source, duration=1)

                audio = r.listen(
                    source,
                    timeout=5,
                    phrase_time_limit=10
                )

            word = r.recognize_google(audio)
            print("Heard:", word)

            if "jarvis" in word.lower():
                print("Wake word detected")

                # ← IMPORTANT: close mic before speaking
                audio = None
                speak("Yes, how can I assist you?")

                # Command input
                with sr.Microphone() as source:
                    print("Listening for command...")
                    r.adjust_for_ambient_noise(
                        source,
                        duration=0.5
                    )
                    audio = r.listen(
                        source,
                        timeout=5,
                        phrase_time_limit=10
                    )
                command = r.recognize_google(audio)
                # ← release audio
                audio = None
                print("Command:", command)
                processCommand(command)
        except sr.UnknownValueError:
            print("Didn't catch that.")
        except Exception as e:
            print("Error:", e)