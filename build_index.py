import json

import chromadb
from sentence_transformers import SentenceTransformer

chunks = []
with open("data/processed/chunks.jsonl", 'r', encoding='utf-8') as f:
    for line in f:
        chunks.append(json.loads(line))

model = SentenceTransformer("intfloat/multilingual-e5-small")
texts = ["passage: " + c["text"] for c in chunks]
embeddings = model.encode(texts, show_progress_bar=True)

client = chromadb.PersistentClient(path="chroma_db")
collection = client.get_or_create_collection("chunks")
collection.upsert(
    ids=[c["id"] for c in chunks],
    embeddings=embeddings,
    documents=[c["text"] for c in chunks],
    metadatas=[{"doc": c["doc"], "lang": c["lang"], "page":c["page"]} for c in chunks]

)

print("Chunks in the index: ",collection.count())