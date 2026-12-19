"""Goal: find the passage closest to a question"""

import chromadb
from sentence_transformers import SentenceTransformer


model = SentenceTransformer("intfloat/multilingual-e5-small")
client =chromadb.PersistentClient(path="chroma_db")

collection = client.get_collection("chunks")

def search(question, k=5):
    """Return the k chunks closest to the question"""
    embedding = model.encode("query: " + question)
    results = collection.query(query_embeddings=[embedding], n_results = k)

    hits = []
    for text, meta, distance in zip(
        results["documents"][0], results["metadatas"][0], results["distances"][0]):
        hits.append({"text":text, "distance": distance, **meta})
    return hits

if __name__ == "__main__":
    while True:
        question = input("\nQuestion (Enter to quit): ").strip()
        if not question:
            break
        for rank, hit in enumerate(search(question), start = 1):
            print(f"--- {rank} | {hit["doc"]} {hit["lang"]} p.{hit["page"]} | distance {hit["distance"]:.3f}")
            print(hit["text"])