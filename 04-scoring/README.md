# Step 4: Scoring and Leaderboard

In this step you'll complete `score.py` — the script that evaluates each model's responses and produces a leaderboard.

## Two Scoring Methods

### Exact Match
For factual questions (12 of 20). The scoring logic:

1. **Normalize** both the expected answer and model response (lowercase, strip whitespace)
2. **Check containment** — does the expected answer appear anywhere in the response?
3. **Score** — 1.0 if found, 0.0 if not

```
Expected: "Paris"
Response: "The capital of France is Paris."
→ "paris" in "the capital of france is paris." → Score: 1.0
```

Why containment instead of strict equality? Models rarely give bare one-word answers. "Paris" and "The capital of France is Paris" are both correct.

### LLM-as-Judge
For open-ended questions (8 of 20). The scoring logic:

1. **Build a judge prompt** — Include the question, expected answer, actual response, and scoring criteria
2. **Call the judge model** — Ask it to score 1–5
3. **Parse the score** — Extract the number from the judge's response
4. **Normalize** — Convert 1–5 to 0.0–1.0

```
Judge prompt:
  "Score this response 1-5...
   Question: Explain photosynthesis
   Response: Plants use sunlight to make food from CO2 and water
   Criteria: Must mention plants, sunlight, CO2 → glucose + oxygen"

Judge response: "4"
Normalized: (4 - 1) / 4 = 0.75
```

> **Important**: The judge model has its own biases and limitations. It might score inconsistently or make mistakes. This is a known limitation of LLM-as-judge — but it still scales far better than human evaluation. In production, companies use their strongest model as the judge and validate with human spot-checks.

## 4.1 Complete `score.py`

Open `score.py` and fill in the six `# YOUR CODE HERE` sections:

1. **`load_results()`** — Read `raw_results.json`
2. **`exact_match_score()`** — Normalize strings and check containment
3. **`llm_judge_score()`** — Call the judge model, parse score, normalize
4. **`score_results()`** — Apply the right scoring method to each result
5. **`display_leaderboard()`** — Aggregate and print the final rankings
6. **`save_scored_results()`** — Write scored results to JSON

### Run it

```bash
python 04-scoring/score.py
```

Expected output:
```
============================================================
Eval Scorer & Leaderboard
Judge model: google/gemma-2-9b-it:free
============================================================

1. Loading raw results...
   Loaded 60 results
   Exact match: 36 | LLM judge: 24

2. Scoring results...
   (LLM judge calls will take a moment)

  Scoring 1/60: Q1 — meta-llama/llama-3.2-3b-instruct:fre... 1.0
  Scoring 2/60: Q1 — mistralai/mistral-7b-instruct:free...   1.0
  ...

3. Leaderboard

   Rank  Model                               Overall  Exact Match  LLM Judge  Errors
   1     google/gemma-2-9b-it:free            82%      92%          68%        0
   2     mistralai/mistral-7b-instruct:free   75%      83%          63%        1
   3     meta-llama/llama-3.2-3b-inst:free    68%      75%          58%        2

4. Saving scored results to results/scored_results.json...
   Saved!
```

## 4.2 Inspect the Scored Results

Open `results/scored_results.json` and look at the scores:

```json
{
    "id": 1,
    "question": "What is the capital of France?",
    "expected_answer": "Paris",
    "model": "meta-llama/llama-3.2-3b-instruct:free",
    "response": "The capital of France is Paris.",
    "score": 1.0,
    "scoring_details": "Match found"
}
```

Look for interesting patterns:
- Which questions do all models get right?
- Which questions do all models struggle with?
- Does the judge score consistently across models?

## 4.3 Experiment (Optional)

- **Change the judge model** — How do scores change with a different judge?
- **Tighten exact match** — Try strict equality instead of containment. How many scores drop?
- **Adjust judge criteria** — Make criteria stricter or more lenient and re-score
- **Add new scoring methods** — Could you implement a "keyword match" scorer that checks for multiple required terms?
- **Judge consistency** — Run the judge twice on the same results. How stable are the scores?

## What You've Learned

By completing this exercise, you've built:

1. **A question bank** with mixed question types and clear expected answers
2. **A batch eval runner** that sends questions to multiple models via API
3. **A dual scoring system** — exact match for factual questions, LLM-as-judge for open-ended
4. **A leaderboard** that aggregates scores and ranks models

This is a miniature version of how AI companies evaluate their models. The real versions have thousands of questions, dozens of scoring methods, and automated CI pipelines — but the core pattern is exactly what you built.

## Cleanup

When you're done:

```bash
# Remove the results
rm -rf results/*.json

# Remove the virtual environment
rm -rf venv
```
