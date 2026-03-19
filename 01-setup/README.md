# Step 1: Setup and Eval Concepts

In this step you'll install dependencies, set up your OpenRouter API key, and learn why evaluation matters.

## What is an Eval Harness?

An **eval harness** is a system that measures how well an LLM performs on a specific set of tasks. It's the most important tool in an AI engineer's toolkit — you can't improve what you can't measure.

Every major AI lab (Anthropic, OpenAI, Google, Meta) runs extensive eval harnesses to:
- **Compare models** — Which model is best for your use case?
- **Catch regressions** — Did the new version get worse at anything?
- **Measure capabilities** — Can the model do math? Follow instructions? Reason?
- **Guide development** — Focus effort where the model is weakest

In this exercise, you'll build a miniature version of exactly what these companies run at scale.

## How Our Eval Harness Works

```
                        THE EVAL PIPELINE
                        =================

  Question Bank       Run Each Question        Score Each Response      Leaderboard
  (questions.json) →  Through Each Model    →  (exact match + LLM     → (aggregate
                      (run_eval.py)             judge) (score.py)        and display)
                            ↓                         ↓
                      raw_results.json          scored_results.json
```

Each stage saves its output to JSON so you can inspect intermediate results — just like real eval pipelines.

## Two Scoring Methods

### 1. Exact Match
For questions with clear, factual answers (e.g., "What is the capital of France?"). We normalize both the expected answer and the model's response (lowercase, strip whitespace) and check if the expected answer appears in the response.

Simple, fast, and unambiguous — but only works for factual questions.

### 2. LLM-as-Judge
For open-ended questions (e.g., "Explain photosynthesis"). We send the model's response to another LLM and ask it to score on a 1–5 scale based on specific criteria.

This is a real technique used in production. It's not perfect — the judge model has its own biases — but it scales far better than human evaluation.

## 1.1 Set Up Your Environment

```bash
# From the project root directory

# Create a virtual environment
python3 -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

## 1.2 Configure Your API Key

```bash
cp .env.example .env
```

Edit `.env` and add your OpenRouter API key (get one at [openrouter.ai/keys](https://openrouter.ai/keys)):

```
OPENROUTER_API_KEY=sk-or-v1-your-actual-key-here
```

> **Cost**: This exercise uses free-tier models, so you won't be charged.

## 1.3 Verify Your Setup

Test that your API key works:

```python
import os
import requests
from dotenv import load_dotenv

load_dotenv()

response = requests.post(
    "https://openrouter.ai/api/v1/chat/completions",
    headers={
        "Authorization": f"Bearer {os.getenv('OPENROUTER_API_KEY')}",
        "Content-Type": "application/json",
    },
    json={
        "model": "meta-llama/llama-3.2-3b-instruct:free",
        "messages": [{"role": "user", "content": "What is 2 + 2?"}],
    },
)

print(response.json()["choices"][0]["message"]["content"])
```

You should see the model answer "4" (probably with some extra words).

## Done?

Once your API key is working, move on to [../02-questions/README.md](../02-questions/README.md).
