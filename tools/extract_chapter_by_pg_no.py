import pdfplumber
from pathlib import Path

PDF_PATH = Path(r"D:\Personal_projects\AI_tutor\class8_science_project\data\raw\science class 8.pdf")

# Known NCERT page numbers for Class 8 Science
CHAPTERS = {
    "force_and_pressure": (140, 158),
    "friction": (159, 169),
    "sound": (170, 184)
}

OUT_DIR = Path("data/chapters")
OUT_DIR.mkdir(parents=True, exist_ok=True)

def extract_pages(pdf_path, out_dir):
    with pdfplumber.open(pdf_path) as pdf:
        for ch_name, (start, end) in CHAPTERS.items():
            text_parts = []
            # convert human page numbers to 0-based indexes
            for i in range(start - 1, end):
                if i < len(pdf.pages):
                    txt = pdf.pages[i].extract_text() or ""
                    text_parts.append(txt + "\n")
            out_path = out_dir / f"{ch_name}.txt"
            out_path.write_text("".join(text_parts), encoding="utf-8")
            print(f"Extracted {ch_name} → {out_path}")

if __name__ == "__main__":
    extract_pages(PDF_PATH, OUT_DIR)
