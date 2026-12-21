"""keyword_search.py: find the chunks that share the most important words with a question."""
import json
import re

from rank_bm25 import BM25Okapi


def tokenize(text):
    """Cut a text into lowercase words."""
    return re.findall(r"\w+", text.lower())


with open("data/processed/chunks.jsonl", encoding="utf-8") as file:
    chunks = [json.loads(line) for line in file]

bm25 = BM25Okapi([tokenize(chunk[___]) for chunk in chunks])     # 1


def keyword_search(question, k=5):
    """Return the k chunks with the best word match."""
    scores = bm25.get_scores(tokenize(___))                      # 2
    ranked = sorted(range(len(chunks)), key=lambda i: scores[i], reverse=___)   # 3
    return [chunks[i] for i in ranked[:___]]                     # 4


if __name__ == "__main__":
    while True:
        question = input("\nQuestion (Enter to quit): ").strip()
        if not question:
            break
        for rank, hit in enumerate(keyword_search(question), start=1):
            print(f"{rank} | {hit['doc']} {hit['lang']} p.{hit['page']}")