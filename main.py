# ==============================================================================
# PROJECT: PDF to Audio Reader
# DESCRIPTION: Opens a file dialog to select a PDF, extracts text page-by-page,
#              and reads it aloud using an offline Text-to-Speech (TTS) engine.
# ==============================================================================

# --- IMPORTS ---
import pyttsx3
import PyPDF2  
from tkinter.filedialog import askopenfilename

# --- MAIN SCRIPT ---

# 1. Initialize the Text-to-Speech engine instance outside the loop
player = pyttsx3.init()

# 2. Open a system file dialog allowing the user to select a PDF file
book_path = askopenfilename()

# Exit cleanly if the user closes the file picker without selecting anything
if book_path:
    # 3. UPDATED: PyPDF2.PdfReader instead of PdfFileReader
    pdfreader = PyPDF2.PdfReader(book_path)

    # 4. UPDATED: len(pdfreader.pages) instead of pdfreader.numPages
    total_pages = len(pdfreader.pages)

    # 5. Loop through every page index sequentially
    for page_num in range(0, total_pages):
        
        # 6. UPDATED: pdfreader.pages[page_num] instead of pdfreader.getPage(page_num)
        current_page = pdfreader.pages[page_num]
        
        # 7. UPDATED: current_page.extract_text() instead of extractText()
        extracted_text = current_page.extract_text()
        
        # 8. Queue the extracted text into the TTS engine's speech pipeline
        if extracted_text and extracted_text.strip():  # Make sure there is actual text to read
            player.say(extracted_text)
            
            # 9. Process queued speech commands
            player.runAndWait()