# app.py
import streamlit as st
from src.ocr_engine import OCREngine
from src.text_extraction import extract_target_line
import json
import os

st.title("Shipping Label OCR - Extract _1_ Line")

uploaded_file = st.file_uploader("Upload a shipping label image", type=["jpg", "jpeg", "png"])

ocr = OCREngine()

if uploaded_file is not None:
    # Save uploaded image temporarily
    temp_path = "temp_input.jpg"
    with open(temp_path, "wb") as f:
        f.write(uploaded_file.read())

    st.image(temp_path, caption="Uploaded Image", use_column_width=True)

    if st.button("Run OCR"):
        with st.spinner("Please wait, it may take few minutes..."):
            results = ocr.extract_text(temp_path)
            target = extract_target_line(results)

        st.subheader("OCR Results")
        for item in results:
            st.write(f"**{item['text']}**  — confidence: `{item['confidence']:.2f}`")

        st.subheader("Extracted Target Line")
        if target:
            st.success(target)
        else:
            st.error("No matching line found.")

        # JSON output (required in task)
        json_output = {
            "target_text": target,
            "ocr_results": results
        }

        st.subheader("JSON Output")
        st.code(json.dumps(json_output, indent=4))

        # Auto-save sample result
        os.makedirs("results", exist_ok=True)
        with open("results/output.json", "w") as f:
            json.dump(json_output, f, indent=4)
