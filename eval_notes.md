# Eval notes

First tests on the search, before plugging in any LLM. Nothing fancy: I ask a question, read the 5 passages that come back, and check if the answer is really in there. Being on the right topic doesn't count.

Setup: `multilingual-e5-small`, chunks of 200 words with 40 overlap, top 5 results. Pages are PDF pages.

## Results

| # | Question | Lang | Right answer | Where | Rank |
|---|---|---|---|---|---|
| 1 | Quel est le taux de créances en souffrance en 2025 ? | FR | 8,8% (base consolidée) and 8,3% (base sociale) | `bam_financial_stability_2025` p. 83 for 8,8%, p. 71 for 8,3% | 1 for 8,8%, 8 for 8,3% |
| 2 | What is the minimum LCR requirement? | EN | 100% since 2019 (started at 60% in 2015) | `lcr` EN p. 8 | 1 |
| 3 | How many credit institutions does Bank Al-Maghrib supervise? | EN | 95 in 2025 (92 in 2024) | `bam_supervision_2025` p. 19 | 1 |
| 4 | What is Bank Al-Maghrib's key policy rate after the March 2025 cut? | EN | 2.25% | `bam_supervision_2025` p. 151 | 1 |
| 5 | What was the default rate of Moroccan households in 2025? | EN | 10.3% | `bam_financial_stability_2025` p. 44 | 2 |
| 6 | Which sector had the highest non-performing loan rate in Morocco in 2025? | EN | Trade, 15.6% | `bam_financial_stability_2025` p. 72 | not found |

So 5 out of 6 have an answer in the top 5. Good start, but 6 questions is way too small to brag about.

## What I noticed

**English questions can find French answers.** Questions 3, 4 and 5 are in English and the reports only exist in French. Still found them at rank 1 or 2.

**Question 1 is kind of a trap.** There are two correct rates depending on the base (sociale or consolidée). The top 5 only gives 8,8%, so the answer is right but not complete. The question itself is too vague, to be fair.

**Question 6 is the one that flopped.** Same question, different wording, and the rank of the right passage (p. 72) changes a lot:

| Wording | Rank |
|---|---|
| "non-performing loan rate" (EN) | 470 |
| "prêts non performants" (FR) | 168 |
| "créances en souffrance" (FR, the term used in the reports) | 4 |

So it's not only about the language, the vocabulary matters too. Looks like the model doesn't really link "non-performing loans" with "créances en souffrance". It's only one case though, so I need more questions to be sure.

**The search always returns something.** Even an empty question gave me 5 results, with a distance of 0.301, about the same as a good answer. So I can't just trust the distance to know when there's no answer.

## To try later

- Rewrite the question with the right banking terms before searching
- Mix this search with a keyword search
- Try a bigger embedding model

Not touching any of it for now. First I finish the whole thing, then I measure, then I improve.


## First answers with the LLM (gemma3:4b)

Question: "Quel est le taux de créances en souffrance des banques marocaines en 2025 ?" Expected: 8.3% (supervision report, p. 13)

| Test | Answer |
|---|---|
| Without the documents | 12-14%, made up |
| With the documents | 10%, cites financial stability p. 44 |
| Same question pasted 3 times by accident | 8.8%, cites supervision p. 112 |

The 10% is real, but it's only for loans to households. The 8.8% is for the whole banking groups, with their subsidiaries. So a good source doesn't mean a good answer. And 8.3% was in the passages, the model just picked the wrong number.

The LCR question was correct, and it said "I don't know" for the World Cup.