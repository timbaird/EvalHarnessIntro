# Step 2: The Question Bank

In this step you'll review the question bank that our eval harness will use.

## Why Questions Matter

The quality of your eval is only as good as the questions you ask. A well-designed question bank should:

- **Cover different topics** — Don't just test one skill
- **Have verifiable answers** — You need to know what "correct" looks like
- **Mix question types** — Some factual, some open-ended
- **Be representative** — Test what you actually care about in production

## Our Question Bank

Open `questions.json` and review the 20 questions. They're split into two types:

### Exact Match Questions (12)

These have short, factual answers. Scoring is simple — does the model's response contain the expected answer?

| Category | Example | Expected |
|----------|---------|----------|
| Geography | "What is the capital of France?" | "Paris" |
| Science | "What is the chemical symbol for gold?" | "Au" |
| Math | "What is the square root of 144?" | "12" |
| History | "In what year did the Berlin Wall fall?" | "1989" |

### LLM-Judge Questions (8)

These are open-ended and require nuanced evaluation. A separate LLM reads the response and scores it 1–5 based on specific criteria.

| Category | Example | What the Judge Looks For |
|----------|---------|------------------------|
| Science | "Explain what photosynthesis is" | Mentions plants, sunlight, CO2 → glucose + oxygen |
| Programming | "Difference between list and tuple in Python" | Explains mutability as the key difference |
| Economics | "Explain supply and demand" | Defines both concepts + how they affect prices |

### Question Format

Each question in `questions.json` has these fields:

```json
{
    "id": 1,
    "question": "What is the capital of France?",
    "expected_answer": "Paris",
    "scoring_method": "exact_match",
    "category": "geography"
}
```

LLM-judge questions have an additional field:

```json
{
    "judge_criteria": "The answer should mention: (1) ... (2) ... Score 5 if ..."
}
```

The `judge_criteria` field tells the judge model exactly what to look for and how to assign scores. Writing good criteria is an art — too vague and the judge is inconsistent, too strict and it penalises valid answers that use different wording.

## What Makes a Good Eval Question?

### For Exact Match
- One clear, unambiguous correct answer
- The answer is a short string (a word, number, or name)
- Not a trick question — tests knowledge, not gotchas

### For LLM-Judge
- Open-ended enough that multiple valid answers exist
- Clear criteria for what "good" looks like
- Criteria are specific enough for consistent scoring
- Tests understanding, not just recall

## Experiment (Optional)

Try adding your own questions to `questions.json`:
- Add a factual question about a topic you know well
- Add an open-ended question with clear judge criteria
- Make sure to increment the `id` and update the metadata counts

## Done?

Once you've reviewed the question bank, move on to [../03-runner/README.md](../03-runner/README.md).
