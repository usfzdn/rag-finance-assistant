# RAG Finance Assistant

A bilingual (French/English) question-answering assistant for banking regulation and the Moroccan banking sector. It answers from public documents (Basel III standards, Bank Al-Maghrib reports) and cites the page each answer comes from.

It runs entirely on a local machine with open models, with no paid API.

**Evaluation on 50 questions: 80% correct answers (35/44), and 6 out of 6 unanswerable questions correctly refused.**

![Terminal demo: a question in French about the RIBAT tool, answered with its source page](assets/demo.gif)

## Problem

Language models give confident answers even when they don't have the information. Asked about the 2025 non-performing loan rate of Moroccan banks without any documents, a small model answered 12 to 14%. The published figure is 8.3%.

In finance, a plausible but wrong figure is worse than no answer. This project aims for an assistant that relies only on its documents, shows its sources, and says so when the answer is not there.

## Approach

```mermaid
flowchart LR
    Q[Question] --> T{English?}
    T -- yes --> TR[Add a French translation]
    T -- no --> S
    TR --> S[Semantic + keyword search]
    S --> P[Top 5 passages]
    P --> L[LLM]
    L --> A[Answer + sources]
```

1. **Preparation.** Ten PDFs are converted to text, cleaned, and split into 1,919 overlapping chunks of up to 200 words.
2. **Translation.** The Moroccan reports exist only in French, so English questions are also translated, using a short banking glossary.
3. **Retrieval.** A semantic search and a keyword search run in parallel. Their rankings are merged and the five best chunks are kept.
4. **Generation.** The model receives only those five chunks. It is instructed to cite them, or to say that it doesn't know.

| Component | Tool |
|---|---|
| PDF extraction | pymupdf4llm |
| Semantic search | multilingual-e5-small, Chroma |
| Keyword search | BM25 |
| Rank merging | Reciprocal Rank Fusion |
| Answer generation | qwen3:8b (Ollama) |
| Question translation | gemma3:4b (Ollama) |
| API | FastAPI |

## Results

The test set contains 50 questions: 44 with an answer in the documents, and 6 without. The unanswerable ones are close to the content on purpose, such as the non-performing loan rate of *Tunisian* banks, when the reports only cover Moroccan banks.

### Retrieval: is a correct page in the top 5?

| Method | Hit rate |
|---|---|
| Semantic search | 34/44 (77%) |
| Keyword search | 28/44 (64%) |
| Hybrid | 34/44 (77%) |
| **Hybrid + question translation** | **37/44 (84%)** |

Hybrid search alone did not improve the total: it gained some pages and lost others. The improvement came from translating the questions, since most of the failures were English questions about French-only reports.

### Answers: same passages and prompt, two models

| | gemma3:4b | qwen3:8b |
|---|---|---|
| Correct | 30/44 (68%) | **35/44 (80%)** |
| Wrong | 10 | **3** |
| Incomplete | 0 | 1 |
| Refused, although an answer exists | 4 | 5 |
| Unanswerable questions refused | 4/6 | **6/6** |

In all five cases where qwen3:8b refused a question it could have answered, retrieval had not found a correct page. Refusing was the right behaviour.

Questions, answers and verdicts are available in [`eval/`](eval/).

## Key findings

**A valid citation does not guarantee a correct answer.** An early version gave a non-performing loan rate of 10% for Moroccan banks, with a real page reference. The figure was on that page, but it applied only to loans to households. This is the most dangerous type of error, because it looks verified.

**Semantic search is weak on proper names.** It missed the passage about RIBAT, a Bank Al-Maghrib assessment tool, although the name appears in the text. Keyword search ranked it first.

**Domain vocabulary matters as much as language.** The Moroccan reports use "créances en souffrance", never "prêts non performants". In semantic search, changing only this term moved the correct passage from rank 168 to rank 4.

**Simple rules can be more reliable than prompts.** The smaller model often ignored the instruction to answer in the language of the question. Detecting the language in Python solved the problem.

## Limitations

- The test set is small: one question changes the score by about 2 points.
- Most test questions and the first round of grading were AI-assisted. The verdicts have not been independently reviewed.
- The translation glossary was written after the test questions, so the 84% hit rate may be slightly optimistic.
- The remaining errors are mostly figures taken from the same page as the correct one. Any figure should be checked against its source.
- The scope is limited to ten documents. The Basel texts are the original standards, not the current consolidated framework.
- This is a portfolio project, not a tool for professional decisions.

## Getting started

**Requirements:** Python (developed with 3.14), [Ollama](https://ollama.com), and preferably a GPU with 8 GB of memory. Commands are for Windows PowerShell.

**1. Install**

```powershell
git clone https://github.com/usfzdn/rag-finance-assistant.git
cd rag-finance-assistant
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
ollama pull qwen3:8b
ollama pull gemma3:4b
```

**2. Download the documents**

The PDFs are not included in this repository. Create the folders, then download the files listed in [`SOURCES.md`](SOURCES.md) and save them under the names given there.

```powershell
mkdir data\raw\en, data\raw\fr, data\processed
```

**3. Build the index** (once)

```powershell
python ingest.py
python chunk.py
python build_index.py
```

**4. Ask questions**

From the terminal:

```powershell
python ask.py
```

Or through the API, with interactive documentation at `http://127.0.0.1:8000/docs`:

```powershell
fastapi dev api.py
```

Example request to `POST /ask`:

```json
{"question": "À quoi sert l'outil RIBAT utilisé par Bank Al-Maghrib ?"}
```

The response contains the answer and the passages given to the model. The API returns 400 for an empty question and 503 if Ollama is unavailable.

**5. Run the evaluation**

```powershell
python evaluate.py
python run_answers.py
```

The first measures retrieval. The second generates all the answers and overwrites `eval/answers.jsonl`.

## Project structure

| File | Role |
|---|---|
| `ingest.py`, `chunk.py`, `build_index.py` | Document preparation and indexing |
| `search.py`, `keyword_search.py`, `hybrid_search.py` | Retrieval |
| `translate.py` | Language detection and question translation |
| `ask.py` | Prompt and answer generation |
| `api.py` | API |
| `evaluate.py`, `run_answers.py`, `eval/` | Evaluation scripts and results |
| `eval_notes.md` | Notes from the first experiments |

## Next steps

- Package the API with Docker
- Reduce errors between neighbouring figures
- Extend the test set
