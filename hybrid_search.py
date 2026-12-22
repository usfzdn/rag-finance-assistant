"""hybrid_search.py: combine the search by meaning and the search by words."""
from keyword_search import keyword_search
from search import search
from translate import is_french, translate


def hybrid_search(question, k=5):
    """Return the k best chunks, using their rank in every search."""
    questions = [question]
    if not is_french(question):
        questions.append(translate(question))

    results = []
    for q in questions:
        results.append(search(q, 20))
        results.append(keyword_search(q, 20))  

    points = {}    # text of the chunk -> its total points
    chunks = {}    # text of the chunk -> the chunk itself

    for hits in results:
        for rank, hit in enumerate(hits, start=1):
            key = hit["text"]
            points[key] = points.get(key, 0) + 1 / (60 + rank)
            chunks[key] = hit

    ranked = sorted(points, key=lambda key: points[key], reverse=True)
    return [chunks[key] for key in ranked[:k]]