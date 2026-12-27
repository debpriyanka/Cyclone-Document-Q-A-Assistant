
from pathlib import Path
import json
from pypdf import PdfReader

BASE_DIR = Path(__file__).resolve().parents[2]

PDF_DIR = BASE_DIR / "documents"
OUTPUT_DIR = BASE_DIR / "prototype" / "data" / "extracted"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

all_pages = []

pdf_files = sorted(PDF_DIR.glob("*.pdf"))

print(f"Total PDF files found: {len(pdf_files)}")

for pdf_path in pdf_files:

    print(f"\nProcessing: {pdf_path.name}")

    reader = PdfReader(str(pdf_path))

    full_text = []

    for page_number, page in enumerate(reader.pages, start=1):

        page_text = page.extract_text() or ""

        full_text.append(page_text)

        if page_text.strip():
            all_pages.append({
                "source": pdf_path.name,
                "page": page_number,
                "text": page_text
            })

    # Keep the original TXT extraction output as a backup
    output_file = OUTPUT_DIR / f"{pdf_path.stem}.txt"

    output_file.write_text(
        "\n".join(full_text),
        encoding="utf-8"
    )

    print(f"Pages extracted: {len(reader.pages)}")

# Save page-level extraction data
pages_file = BASE_DIR / "prototype" / "data" / "pages.json"

with open(pages_file, "w", encoding="utf-8") as f:
    json.dump(all_pages, f, indent=4, ensure_ascii=False)

print("\nExtraction completed!")
print(f"Total pages with text: {len(all_pages)}")
print(f"Page-level data saved to: {pages_file}")
