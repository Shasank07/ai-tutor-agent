# tools/extract_text.py
import pdfplumber
from pathlib import Path

PDF_PATH = Path(r"D:\Personal_projects\AI_tutor\class8_science_project\data\raw\science class 8.pdf")
OUT_TEXT = Path("data/raw/science_class8_full.txt")

def extract_text(pdf_path=PDF_PATH, out_path=OUT_TEXT):
    out_path.parent.mkdir(parents=True, exist_ok=True)
    text_parts = []
    with pdfplumber.open(pdf_path) as pdf:
        for i, page in enumerate(pdf.pages):
            txt = page.extract_text() or ""
            text_parts.append(f"\n\n--- PAGE {i+1} ---\n\n")
            text_parts.append(txt)
    out_path.write_text("".join(text_parts), encoding="utf-8")
    print(f"Extracted text saved to {out_path}")

if __name__ == "__main__":
    extract_text()
