import pytesseract
from PIL import Image

def extract_text(image_path):
    """
    Takes an image path and returns extracted text using Tesseract OCR.
    """
    try:
        img = Image.open(image_path)
        text = pytesseract.image_to_string(img)
        return text.strip()
    except Exception as e:
        return f" Error extracting text: {e}"
