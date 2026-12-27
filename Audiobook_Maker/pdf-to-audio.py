import pyttsx3
import PyPDF2
import os
from tkinter.filedialog import askopenfilename

print("Select the PDF from File Explorer")
book = askopenfilename()
pdfreader = PyPDF2.PdfReader(book)
pages = len(pdfreader.pages)

file_name = input("Enter file name to save : ")
print("Recording...")

# Collect all text from PDF
lang = "en"
full_text = ""
for num in range(pages):
    page = pdfreader.pages[num]
    text = page.extract_text()
    if text:
        full_text += text + " "  # add space between pages

# Initialize engine once
player = pyttsx3.init()

# Save the entire text to audio file
output_file = os.path.join(os.getcwd(), file_name +".wav")  # safer to use WAV
player.save_to_file(full_text, output_file)
player.runAndWait()

print("Audiobook created successfully")
print("Saved to:", output_file)
