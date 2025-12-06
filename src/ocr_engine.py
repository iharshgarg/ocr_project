import easyocr
import cv2
from src.preprocessing import auto_rotate, basic_preprocess
from src.text_extraction import extract_target_line


class OCREngine:
    def __init__(self, lang_list=['en'], gpu=False):
        self.reader = easyocr.Reader(lang_list, gpu=gpu)

    def read_image(self, image_path):
        image = cv2.imread(image_path)
        if image is None:
            raise FileNotFoundError(f"Could not load image: {image_path}")
        return image

    def extract_text(self, image_path):
        image = self.read_image(image_path)

        # Auto-rotate
        image = auto_rotate(image)

        # Preprocess before OCR
        processed = basic_preprocess(image)

        results = self.reader.readtext(processed)

        extracted_lines = []
        for bbox, text, conf in results:
            extracted_lines.append({
                "text": text,
                "confidence": conf
            })

        return extracted_lines


if __name__ == "__main__":
    ocr = OCREngine()
    output = ocr.extract_text("test.jpg")

    print("\n=== OCR RESULTS ===")
    for line in output:
        print(f"{line['text']}  (conf: {line['confidence']:.2f})")


    # 🔥 Extract the target text containing '_1_'
    target = extract_target_line(output)
    print("\n=== TARGET LINE ===")
    print(target)