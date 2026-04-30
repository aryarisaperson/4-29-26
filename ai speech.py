import speech_recognition as srsrsr
import pyttsx3
from googletrans import Translator

def speak(text, language="en"):
    engine=pyttsx3.init()
    engine.setProperty('rate', 150)
    voices=engine.getProperty('voices')

    if language =="en":
        engine.setProperty('voice', voices[0].id)
    else:
        engine.setProperty('voice', voices[1].id)

    engine.say(text)
    engine.runAndWait()

def speech_to_text():
    recognizer=srsrsr.Recognizer()
    with srsrsr.Microphone() as source:
        print("please speak in english...")
        audio=recognizer.listen(source)

    try:
        print("recognizing speech...")
        text=recognizer.recognize_google(audio, language="en-US")
        print(f"you said: {text}")
        return text
    except srsrsr.UnknownValueError:
        print("couldnt understand audio")
    except srsrsr.RequestError as e:
        print(f"api error: {e}")
    return ""
    
def translate(text, target_language="en"):
    translator=Translator()
    translation=translator.translate(text, dest=target_language)
    print(f"transl;ated text: {translation.text}")
    return translation.text

def display_language_option():
    print("avbailable languages:")
    print("1. hindi")
    print("2. tamil")
    print("3. telegu")
    print("4. bengali")
    print("5. marathi")
    print("6. gujarati")
    print("7. malayalam")
    print("8. punjabi")
    choice=input("choose the number\n-")
    language_dict={
        "1": "hi",
        "2": "ta",
        "3": "te",
        "4": "bn",
        "5": "mr",
        "6": "gu",
        "7": "ml",
        "8": "pa",
    }
    return language_dict.get(choice, "es")

def main():
    target_language=display_language_option()
    original_text=speech_to_text()
    if original_text:
        translated_text=translate(original_text, target_language=target_language)
        speak(translated_text, language="en")
        print("translation spoken out!")

if __name__=="__main__":
    main()