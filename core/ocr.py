import pytesseract
from pytesseract import Output

def run_ocr(img):
    data = pytesseract.image_to_data(
        img,
        output_type=Output.DICT,
        config='--oem 3 --psm 11'
    )
    return data