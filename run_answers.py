import json

from ask import ask

with open ("eval/questions.jsonl", encoding='utf-8') as file, \
    open ("eval/answers.jsonl", "w", encoding="utf-8") as out:
    for line in file:
        q = json.loads(line)
        answer, hits = ask(q["question"])
        record = {
            "id": q["id"],
            "question": q["question"],
            "expected": q["answer"],
            "answer": answer,
            "passages": [[h["doc"], h["lang"], h["page"]] for h in hits]
        }
        out.write(json.dumps(record, ensure_ascii=False) + "\n")
        print(q["id"], " done")