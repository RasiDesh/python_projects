import pdfplumber
from gtts import gTTS

#Enter the name of your pdf file here
pdf_path = "New Biotechnology Class XI Prelims.pdf"
pdf = pdfplumber.open(pdf_path)
page = pdf.pages[16]
text = page.extract_text()
print(text)
pdf.close()

#convert text to audio
language = 'en'
gtts_transformer = gTTS(text = text, lang = language)
gtts_transformer.save("index.mp3")
print("WORK DONE !!") 
