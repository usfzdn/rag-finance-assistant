from pathlib import Path
import json
pages=[]
with open("data/processed/pages.jsonl","r",encoding="utf-8") as f:

    for line in f:
        record = json.loads(line)
        pages.append(record)

print("Pages loaded!",len(pages))

first = pages[0]
print(first["doc"], first["lang"], first["page"])