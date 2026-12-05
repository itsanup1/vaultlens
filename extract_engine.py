
from PIL import Image

import docx
import pytesseract
import pymupdf
import os

def extract_from_pdf(self, path):
    pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
    

    os.environ["TESSDATA_PREFIX"] = (
        r"C:\Program Files\Tesseract-OCR\tessdata"
    )
    doc = pymupdf.open(path)
    extracted_text = []
    with open("output.txt", "w", encoding="utf-8") as out:

        for page in doc:
            tp = page.get_textpage_ocr(
                language="eng",
                dpi=300,
                full=True
            )
            text = page.get_text(textpage=tp)
            if not text:

                pix = page.get_pixmap(
                    matrix=pymupdf.Matrix(2, 2),
                    alpha=False
                )

                image = Image.frombytes(
                    "RGB",
                    [pix.width, pix.height],
                    pix.samples
                )

                text = pytesseract.image_to_string(image)

            extracted_text.append(text)
            out.write(text)

    
    doc.close()