import pymupdf4llm
from pymupdf4llm.ocr import OCRMode
from pathlib import Path
import json
import re

def clean(text):
    # 1. Remove chart numbers (picture-text blocks)
    text = re.sub(r"<!-- Start of picture text -->.*?<!-- End of picture text -->", "", text, flags=re.DOTALL)
    # 2. Replace <br> with a space
    text = text.replace("<br>", " ")
    # 3. Collapse 3+ empty lines into one empty line
    text = re.sub(r"\n\s*\n\s*\n+", "\n\n", text)
    return text.strip()

with open("data/processed/pages.jsonl","w",encoding="utf-8") as out:
    for lang in ["fr", "en"]: 
        folder = Path("data/raw/"+lang)
        for pdf_path in folder.glob('*.pdf'):
            doc_name = pdf_path.stem
            pages = pymupdf4llm.to_markdown(pdf_path, use_ocr = OCRMode.NEVER, header = False, footer = False, page_chunks = True)
            print("Doc name: ",doc_name," Doc length: ",len(pages))
            for page in pages:
                text = clean(page["text"])
                if len(text) < 50:
                    continue
                if re.search(r"\.{10,}", text):   # table of contents (lines of dots)
                    continue
                record ={"doc": doc_name, "lang": lang, "text":text,"page":page["metadata"]["page_number"]}
                out.write(json.dumps(record, ensure_ascii=False) + "\n")