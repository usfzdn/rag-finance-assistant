import json

from hybrid_search import hybrid_search

def first_hit(question, pages):
    """ Return the rank of the first right page, or None if not found"""
    for rank, hit in enumerate(hybrid_search(question, k=5), start = 1):
        if [hit["doc"], hit["lang"], hit["page"]] in pages:
            return rank
    return None

if __name__ == "__main__":
    found = 0
    total = 0

    with open("eval/questions.jsonl", encoding="utf-8",) as file:
        for line in file:
            q = json.loads(line)
            if not q["pages"]:
                continue

            total +=1
            rank = first_hit(q["question"], q["pages"])
            if rank is not None:
                found +=1
            print(f"{q['id']} ({q['lang']}) rank: {rank}")

    print(f"\nHit rate: {found}/{total} = {found/total:.0%}")