from gtts import gTTS

#prints the list of languages available in gtts
print("List of languages available in gtts")
from gtts.lang import tts_langs
languages = tts_langs()
for code, name in languages.items():
    print(f"{code} : {name}")
print("Enter the language code from the above list to convert text into audio")
 
#text to speech conversion
language = input("Enter language code : ")
text = input("Enter text to convert into audio : ")
file_name = input("Enter file name to save : ")
gtts_transformer = gTTS(text = text, lang = language)
gtts_transformer.save(file_name +".mp3")
print("WORK DONE !!") 
