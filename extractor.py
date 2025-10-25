# utils/extractor.py
from PyPDF2 import PdfReader
from PIL import Image
import pytesseract
import io

def extract_text_from_pdf(file):
    reader = PdfReader(file)
    text = "".join(page.extract_text() or "" for page in reader.pages)
    return text.strip()

def extract_text_from_image(file):
    image = Image.open(io.BytesIO(file.read()))
    text = pytesseract.image_to_string(image)
    return text.strip()

def extract_text_from_txt(file):
    return file.read().decode("utf-8").strip()

def extract_content(file):
    """Handles different file types and returns extracted text."""
    if file.type == "application/pdf":
        return extract_text_from_pdf(file)
    elif file.type.startswith("image/"):
        return extract_text_from_image(file)
    elif file.type == "text/plain":
        return extract_text_from_txt(file)
    else:
        return ""
