import os
import json
from PIL import Image
import pytesseract
import re

# OPTIONAL: force tesseract path if PATH is broken
pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)

ROOT_DIR = r"screenshots"
OUTPUT_JSON = "gacha_history.json"

OCR_CONFIG = r"""
--oem 3
--psm 6
-c preserve_interword_spaces=1
"""

records = []

def parse_text(text):
    lines = [l.strip() for l in text.splitlines() if l.strip()]
    for line in lines:
        # Example line pattern:
        # Scorching Night's End  Afternoon Glimmer into the Green  2025/12/20 23:01
        m = re.search(
            r"(.+?)\s{2,}(.+?)\s{2,}(\d{4}/\d{2}/\d{2}\s+\d{2}:\d{2})",
            line
        )
        if m:
            records.append({
                "name": m.group(1),
                "banner": m.group(2),
                "time": m.group(3)
            })

for root, _, files in os.walk(ROOT_DIR):
    for file in files:
        if file.lower().endswith((".png", ".jpg", ".jpeg")):
            path = os.path.join(root, file)
            try:
                img = Image.open(path).convert("L")  # grayscale
                text = pytesseract.image_to_string(img, config=OCR_CONFIG)
                parse_text(text)
            except Exception as e:
                print(f"[ERROR] {path}: {e}")

with open(OUTPUT_JSON, "w", encoding="utf-8") as f:
    json.dump(records, f, indent=2, ensure_ascii=False)

print(f"Saved {len(records)} records to {OUTPUT_JSON}")
