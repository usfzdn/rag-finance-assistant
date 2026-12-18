"""
chunk.py: split cleaned pages (one by one) into smaller overlapping chunks

Input: data/processed/pages.jsonl 
Output: data/processed/chunks.jsonl
"""
import json


def chunk_split(text,size=200,overlap=40):
    """Each chunk will have the size 'size'.
    Consecutive chunks share overlap words. In other words, a sentence cut at the 
    end of one chunk is still complete at the start of the next one.
    """
    
    words = text.split()
    step = size - overlap
    chunks =[]
    for start in range(0,len(words),step):
        piece = words[start:start+size]
        chunks.append(" ".join(piece))
        if start+size>=len(words):                          # Stop once a chunk reaches the end of the text
            break
    return chunks


pages=[]
with open("data/processed/pages.jsonl","r",encoding="utf-8") as f:

        for line in f:
            record = json.loads(line)
            pages.append(record)

with open("data/processed/chunks.jsonl","w",encoding="utf-8") as out:
    total = 0
    for page in pages:
        page_chunks = chunk_split(page["text"])
        for i, chunk_text in enumerate(page_chunks):
            record = {
                "id": f"{page['doc']}_{page['lang']}_p{page['page']}_c{i}",
                "doc": page["doc"],
                "lang": page["lang"],                                             
                "text": chunk_text,
            }
            out.write(json.dumps(record, ensure_ascii=False) + "\n")

            total +=1



print("Total chunks:", total)
#with open("data/processed/chunks.jsonl", "r", encoding="utf-8") as f:
#    longest = max(len(json.loads(line)["text"].split()) for line in f)
#print("Longest chunk in the file:", longest)
