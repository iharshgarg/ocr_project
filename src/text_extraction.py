# text_extraction.py

def extract_target_line(ocr_results):
    """
    Extract the shipping ID line based on:
    - Must contain '_1_' (best case)
    - If not found, then '_1'
    - If still not found, fallback to '_'
    
    AND must:
    - Start with '16' or '15'
    - Be at least 10 characters long
    """

    pat1 = "_1_"
    pat2 = "_1"
    pat3 = "_"

    def is_valid(text):
        """Check required conditions."""
        text_stripped = text.strip()
        return (
            len(text_stripped) >= 15 and
            (text_stripped.startswith("16") or text_stripped.startswith("15"))
        )

    # ----- 1. Try '_1_' -----
    for item in ocr_results:
        text = item["text"]
        if pat1 in text and is_valid(text):
            return text

    # ----- 2. Try '_1' -----
    for item in ocr_results:
        text = item["text"]
        if pat2 in text and is_valid(text):
            return text

    # ----- 3. Try '_' -----
    for item in ocr_results:
        text = item["text"]
        if pat3 in text and is_valid(text):
            return text

    return None
