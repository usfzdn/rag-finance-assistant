"""ask.py: answer a question using only the retrieved passages."""
import ollama

from search import search                                         # 1

MODEL = "gemma3:4b"

PROMPT = """Answer the question using ONLY the passages below.
Answer in the same language as the question.
After each fact, cite its source exactly as written in the brackets.
If the passages do not contain the answer, say that you don't know.

Passages:
{context}

Question: {question}
Answer:"""


def ask(question):
    """Return the model's answer and the passages it was given."""
    hits = search(question)                                          # 2
    context = "\n\n".join(
        f"[{h['doc']}, {h['lang']}, p. {h['page']}]\n{h['text']}" for h in hits   # 3
    )
    response = ollama.chat(
        model=MODEL,
        messages=[{"role": "user", "content": PROMPT.format(context=context, question=question)}],   # 4
        options={"temperature": 0, "num_ctx": 8192},
    )
    return response["message"]["content"], hits


if __name__ == "__main__":
    while True:
        question = input("\nQuestion (Enter to quit): ").strip()
        if not question:
            break
        answer, hits = ask(question)
        print("\n" + answer)
        print("\nPassages given to the model:")
        for h in hits:
            print(f"- {h['doc']} {h['lang']} p.{h['page']}")