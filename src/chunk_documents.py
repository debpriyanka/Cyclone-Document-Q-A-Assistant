
from pathlib import Path
import json
import re

BASE_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = BASE_DIR / "prototype" / "data"

PAGES_FILE = DATA_DIR / "pages.json"
OUTPUT_FILE = DATA_DIR / "chunks.json"

CHUNK_SIZE = 800
CHUNK_OVERLAP = 150

with open(PAGES_FILE, "r", encoding="utf-8") as f:
    pages = json.load(f)

all_chunks = []

print(f"Total pages loaded: {len(pages)}")

for page_data in pages:

    text = re.sub(r"\s+", " ", page_data["text"]).strip()

    if not text:
        continue

    start = 0
    page_chunks = 0

    while start < len(text):

        end = start + CHUNK_SIZE
        chunk_text = text[start:end].strip()

        if chunk_text:
            all_chunks.append({
                "chunk_id": (
                    f"{Path(page_data['source']).stem}"
                    f"_page{page_data['page']}_{page_chunks + 1}"
                ),
                "source": page_data["source"],
                "page": page_data["page"],
                "text": chunk_text
            })

            page_chunks += 1

        if end >= len(text):
            break

        start = end - CHUNK_OVERLAP

print(f"\nTotal chunks created: {len(all_chunks)}")

with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    json.dump(all_chunks, f, indent=4, ensure_ascii=False)

print("Chunking completed!")
print(f"Saved to: {OUTPUT_FILE}")

if all_chunks:
    print("\nExample chunk:")
    print(json.dumps(all_chunks[0], indent=4, ensure_ascii=False))
