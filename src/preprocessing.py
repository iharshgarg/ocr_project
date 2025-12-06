# preprocessing.py
import cv2

def basic_preprocess(image):
    """
    Very simple preprocessing to improve OCR accuracy.
    - Convert to grayscale
    - Resize (upscale) for better character visibility
    - Light denoising
    - Adaptive thresholding
    """
    # 1. Grayscale
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # 2. Upscale (EasyOCR works better with bigger text)
    h, w = gray.shape
    scale_factor = 2.5
    gray = cv2.resize(gray, (int(w * scale_factor), int(h * scale_factor)))

    # 3. Denoise
    denoised = cv2.fastNlMeansDenoising(gray, h=10)

    # 4. Adaptive threshold to improve contrast
    thresh = cv2.adaptiveThreshold(
        denoised,
        255,
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY,
        31,
        5
    )

    return thresh


def auto_rotate(image):
    """
    Rotates the image in steps of 90 degrees and picks the orientation
    with the highest OCR confidence.
    """
    from easyocr import Reader
    import numpy as np
    reader = Reader(['en'], gpu=False)

    best_conf = -1
    best_img = image

    # Try 0°, 90°, 180°, 270°
    for angle in [0, 90, 180, 270]:
        if angle == 0:
            rotated = image
        else:
            rotated = cv2.rotate(image, {
                90: cv2.ROTATE_90_CLOCKWISE,
                180: cv2.ROTATE_180,
                270: cv2.ROTATE_90_COUNTERCLOCKWISE
            }[angle])

        # Preprocess rotated image
        prep = basic_preprocess(rotated)

        results = reader.readtext(prep)

        if results:
            avg_conf = sum(r[2] for r in results) / len(results)
        else:
            avg_conf = 0

        if avg_conf > best_conf:
            best_conf = avg_conf
            best_img = rotated

    return best_img
