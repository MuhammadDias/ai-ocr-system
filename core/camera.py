import cv2
import pytesseract
from core.preprocess import preprocess_image
from core.ocr import run_ocr
from core.visualize import draw_boxes


pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


def run_camera_ocr():
    cap = cv2.VideoCapture(0)

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        processed = preprocess_image(frame)
        data = run_ocr(processed)
        result = draw_boxes(frame, data)

        cv2.imshow('OCR Camera', result)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()