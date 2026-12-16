import pymupdf4llm
from pymupdf4llm.ocr import OCRMode
from pathlib import Path
import json

with open("data/processed/pages.jsonl","w",encoding="utf-8") as out:
    for lang in ["fr", "en"]: 
        folder = Path("data/raw/"+lang)
        for pdf_path in folder.glob('*.pdf'):
            doc_name = pdf_path.stem
            pages = pymupdf4llm.to_markdown(pdf_path, use_ocr = OCRMode.NEVER, header = False, footer = False, page_chunks = True)
            print("Doc name: ",doc_name," Doc length: ",len(pages))
            for page in pages:
                text = page["text"].strip()
                if len(text) < 50:
                    continue
                record ={"doc": doc_name, "lang": lang, "text":text,"page":page["metadata"]["page_number"]}
                out.write(json.dumps(record, ensure_ascii=False) + "\n")