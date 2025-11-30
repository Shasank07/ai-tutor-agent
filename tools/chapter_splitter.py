# tools/chapter_splitter.py
from pathlib import Path
import re

INPUT = Path("data/raw/science_class8_full.txt")
OUT_DIR = Path("data/chapters")
CHAPTER_TITLES = ["Force and Pressure", "Friction", "Sound"]

def split_chapters(input_path=INPUT, out_dir=OUT_DIR, titles=CHAPTER_TITLES):
    text = input_path.read_text(encoding="utf-8")
    out_dir.mkdir(parents=True, exist_ok=True)
    # naive: split by title occurrences
    # build regex to find titles (case-insensitive)
    pattern = "(" + "|".join(re.escape(t) for t in titles) + ")"
    parts = re.split(pattern, text, flags=re.IGNORECASE)
    # result structure from re.split: [prefix, title1, content1, title2, content2,...]
    for i in range(1, len(parts), 2):
        title = parts[i].strip()
        content = parts[i+1].strip() if i+1 < len(parts) else ""
        safe_name = title.replace(" ", "_").lower()
        filepath = out_dir / f"{safe_name}.txt"
        filepath.write_text(content, encoding="utf-8")
        print(f"Wrote chapter '{title}' -> {filepath}")

if __name__ == "__main__":
    split_chapters()
