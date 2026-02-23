import pdfplumber
import pytesseract

text_data = ""

with pdfplumber.open("document.pdf") as pdf:
    for page in pdf.pages:
        text = page.extract_text()

        if text:
            # Text-based PDF
            text_data += text + "\n"
        else:
            # Scanned PDF → OCR
            image = page.to_image(resolution=300).original
            text_data += pytesseract.image_to_string(image)

# Save extracted text
with open("raw_text.txt", "w", encoding="utf-8") as f:
    f.write(text_data)

print("Text extracted successfully.")