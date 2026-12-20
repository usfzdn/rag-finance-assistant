"""ask.py: answer a question using only the retrieved passages."""
import ollama

from search import search                                         # 1

MODEL = "gemma3:4b"

PROMPT = """Answer the question using ONLY the passages below.
After each fact, cite its source exactly as written in the brackets.
If the passages do not contain the answer, say that you don't know.
An answer close to what is written in one of the documents does not necessarily mean the answer is correct.
Check that the country, year and group in the passage match the question. If they don't, say that you don't know.

Passages:
{context}

Question: {question}

{language_rule}
Answer:"""


# Common French words, used to tell which language the question is in
FRENCH_WORDS = {"l", "la", "le", "les", "des", "du", "de", "est", "une", "au", "aux", "par", "pour",
                "dans", "quel", "quelle", "quels", "quelles", "quoi", "combien", "comment"}

FRENCH_RULE = "Réponds en français. Si tu ne sais pas, écris : Je ne sais pas."
ENGLISH_RULE = "Answer in English, even if the passages are in French. If you don't know, write: I don't know."


def is_french(question):
    """Return True if the question contains at least one common French word."""
    words = question.lower().replace("'", " ").replace("’", " ").split()
    return any(word in FRENCH_WORDS for word in words)


def ask(question):
    """Return the model's answer and the passages it was given."""
    hits = search(question)                                          # 2
    context = "\n\n".join(
        f"[{h['doc']}, {h['lang']}, p. {h['page']}]\n{h['text']}" for h in hits   # 3
    )
    language_rule = FRENCH_RULE if is_french(question) else ENGLISH_RULE
    prompt = PROMPT.format(context=context, question=question, language_rule=language_rule)
    response = ollama.chat(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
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