# Shipping Label OCR Extraction

This project is a minimal, beginner‑friendly OCR pipeline built to extract shipping label IDs containing the pattern `_1_` and `_1` from waybill images.

## Features
- EasyOCR engine (open-source)
- Auto rotation
- Preprocessing: upscale, denoise, threshold
- Pattern-based extraction rules
- Streamlit frontend with JSON output

## Installation
pip install -r requirements.txt

## Run App
streamlit run app.py
