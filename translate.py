"""translate.py: translate an English question into French banking vocabulary."""
import ollama

MODEL = "gemma3:4b"

PROMPT = """Translate this question into French, using the vocabulary of banking reports.
If one of these English terms appears in the question, use its French translation. Ignore all the others:
- non-performing loans, bad loans = créances en souffrance
- doubtful loans = créances douteuses
- default rate = taux de défaut
- provision coverage = taux de couverture par les provisions
- key policy rate = taux directeur
- home loans = crédits à l'habitat
- return on equity (ROE) = rentabilité des fonds propres (ROE)
- net profit = résultat net
- securities lending = prêt de titres
- individual basis = base sociale
- consolidated basis = base consolidée
Reply with the translation only. Do not add anything that is not in the question.

Question: {question}"""


# Common French words, used to tell which language the question is in
FRENCH_WORDS = {"l", "la", "le", "les", "des", "du", "de", "est", "une", "au", "aux", "par", "pour",
                "dans", "quel", "quelle", "quels", "quelles", "quoi", "combien", "comment"}


def is_french(question):
    """Return True if the question contains at least one common French word."""
    words = question.lower().replace("'", " ").replace("’", " ").split()
    return any(word in FRENCH_WORDS for word in words)


def translate(question):
    """Return the question in French."""
    response = ollama.chat(
        model=MODEL,
        messages=[{"role": "user", "content": PROMPT.format(question=question)}],
        options={"temperature": 0},
    )
    return response["message"]["content"].strip()


if __name__ == "__main__":
    while True:
        question = input("\nEnglish question (Enter to quit): ").strip()
        if not question:
            break
        print(translate(question))