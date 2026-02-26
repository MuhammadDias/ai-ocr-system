import cv2

def draw_boxes(img, data):
    for i in range(len(data['text'])):
        if float(data['conf'][i]) > 60:
            print(data['text'][i], data['conf'][i])
            x = data['left'][i]
            y = data['top'][i]
            w = data['width'][i]
            h = data['height'][i]
            cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 2)
    return img
