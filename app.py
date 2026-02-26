import cv2
import pytesseract
from core.preprocess import preprocess_image
from core.ocr import run_ocr
from core.visualize import draw_boxes


pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


img = cv2.imread('assets/test.jpeg')
processed = preprocess_image(img)
data = run_ocr(processed)
result = draw_boxes(img, data)


cv2.imshow('OCR Result', result)
cv2.waitKey(0)
cv2.destroyAllWindows()
# from core.camera import run_camera_ocr


# run_camera_ocr()