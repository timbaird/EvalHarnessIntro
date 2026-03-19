# Step 3: Running the Eval

In this step you'll complete `run_eval.py` — the script that sends every question to every model and collects the raw responses.

## How the Runner Works

```
For each of 20 questions:
    For each of 3 models:
        → Send question to model via OpenRouter
        → Record the response and timing
        → Save to results list

= 60 total API calls → saved to results/raw_results.json
```

## 3.1 Complete `run_eval.py`

Open `run_eval.py` and fill in the four `# YOUR CODE HERE` sections:

1. **`load_questions()`** — Read and parse `questions.json`
2. **`call_model()`** — Send a question to an OpenRouter model and return the response
3. **`run_eval()`** — Loop through all questions × all models
4. **`save_results()`** — Write results to JSON

### Run it

```bash
python 03-runner/run_eval.py
```

Expected output:
```
============================================================
Eval Runner
Models: 3
  - meta-llama/llama-3.2-3b-instruct:free
  - mistralai/mistral-7b-instruct:free
  - google/gemma-2-9b-it:free
============================================================

1. Loading questions...
   Loaded 20 questions

2. Running eval (60 total API calls)...
   This may take a few minutes with free-tier models.

  [1/60]  meta-llama/llama-3.2-3b-instruct:free — What is the capital of...  ✓
  [2/60]  mistralai/mistral-7b-instruct:free — What is the capital of...  ✓
  [3/60]  google/gemma-2-9b-it:free — What is the capital of...  ✓
  ...

   Done! 58 successful, 2 failed

3. Saving results to results/raw_results.json...
   Saved!

Next step: python 04-scoring/score.py
```

> **Note**: Free-tier models sometimes have rate limits or temporary outages. Failures are expected — the runner records them as errors and continues. The scoring step will handle missing responses.

## 3.2 Inspect the Raw Results

After running, open `results/raw_results.json` and look at a few entries:

```json
{
    "id": 1,
    "question": "What is the capital of France?",
    "expected_answer": "Paris",
    "scoring_method": "exact_match",
    "category": "geography",
    "model": "meta-llama/llama-3.2-3b-instruct:free",
    "response": "The capital of France is Paris.",
    "duration_seconds": 1.23,
    "error": null
}
```

Notice:
- Each entry has ALL the original question fields plus the model's response
- The `error` field is `null` for successful calls
- The `response` is the raw text from the model — not yet scored

## Key Concepts

### Why save intermediate results?
Real eval pipelines separate "running" from "scoring." This lets you:
- Re-run scoring with different criteria without re-calling the models
- Debug issues by inspecting raw responses
- Add new scoring methods later without re-running the expensive API calls

### Why handle errors gracefully?
In a 60-call batch, some will fail (rate limits, timeouts, model unavailability). A robust pipeline records the error and continues rather than crashing. This is a pattern you'll see in every production system.

## Done?

Once `raw_results.json` is saved, move on to [../04-scoring/README.md](../04-scoring/README.md).
