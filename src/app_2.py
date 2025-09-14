"""
    Demonstration using PyTesseract and Tesseract

    There really isn't a way to preserve the images as can be done with
    MistralAI
"""

import pytesseract
from pdf2image import convert_from_bytes

with open("./res/test.pdf", "rb") as rfs:
    pdf_bytes = rfs.read()

    images = convert_from_bytes(pdf_bytes)

    custom_config = r"--oem 3 --psm 6"

    pdf_text = "\n\n".join(
        pytesseract.image_to_string(image, config=custom_config) for image in images
    )

    #   remove null terminating byte
    pdf_text = pdf_text.replace('\x00', '')


    with open("tesseract_output.txt", "w") as wfs:
        wfs.write(pdf_text)