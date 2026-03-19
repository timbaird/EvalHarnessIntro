# Eval Harness Intro

A hands-on exercise where you build a miniature LLM evaluation harness — the same kind of tool that AI companies use to measure and compare model performance.

## What You'll Learn

1. **Eval Design** — How to write good evaluation questions with clear expected answers
2. **Batch Model Testing** — Run the same questions through multiple models via OpenRouter
3. **Automated Scoring** — Score responses with exact match and LLM-as-judge
4. **Leaderboard Analysis** — Aggregate scores and rank models

## Why This Matters

Evaluation is the most important skill in LLM engineering. Every major AI lab (Anthropic, OpenAI, Google, Meta) runs eval harnesses to compare models, catch regressions, and guide development. In this exercise, you do the real thing in miniature.

## Prerequisites

- Python 3.10+
- An OpenRouter account ([openrouter.ai](https://openrouter.ai)) — free tier is sufficient
- Internet connection (for API calls)

## Project Structure

```
EvalHarnessIntro/
├── 01-setup/           # Step 1: Get an API key and understand eval concepts
├── 02-questions/       # Step 2: 20-question eval bank (12 exact match, 8 open-ended)
├── 03-runner/          # Step 3: Run questions through 3 models, save raw results
├── 04-scoring/         # Step 4: Score with exact match + LLM-as-judge, print leaderboard
├── results/            # Output directory for JSON results
├── .env.example        # Template for your API key
└── requirements.txt    # Python dependencies
```

## The Pipeline

```
questions.json → run_eval.py → raw_results.json → score.py → scored_results.json + leaderboard
```

Each stage saves JSON so you can inspect intermediate results — just like real eval pipelines.

## Getting Started

### 1. Clone this repo

```bash
git clone <repo-url>
cd EvalHarnessIntro
```

### 2. Create a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set up your API key

```bash
cp .env.example .env
# Edit .env and add your OpenRouter API key
```

### 5. Follow the exercises in order

Start with [01-setup/README.md](01-setup/README.md) and work through each numbered directory.

## Tech Stack

| Component | Tool | Why |
|-----------|------|-----|
| LLM Access | [OpenRouter](https://openrouter.ai) | Unified API for many models, free tier available |
| HTTP Calls | Python `requests` | No framework magic — you see every API call |
| Data Format | JSON | Human-readable, inspectable intermediate results |

## Models We'll Evaluate

All models are free tier on OpenRouter:

| Model | Parameters | Role |
|-------|-----------|------|
| `meta-llama/llama-3.2-3b-instruct:free` | 3B | Eval target (small) |
| `mistralai/mistral-7b-instruct:free` | 7B | Eval target (medium) |
| `google/gemma-2-9b-it:free` | 9B | Eval target (large) + LLM judge |

> **Note**: Free model availability changes over time. Check [openrouter.ai/models](https://openrouter.ai/models) for current options.

## Scoring Methods

| Method | Used For | How It Works |
|--------|----------|-------------|
| Exact Match | Factual questions (12) | Check if expected answer appears in response |
| LLM-as-Judge | Open-ended questions (8) | Another model scores 1–5 based on criteria |
