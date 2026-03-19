"""
run_eval.py — Eval Runner Script

This script loads the question bank, sends each question to multiple
OpenRouter models, and saves the raw results to JSON.

Run this AFTER reviewing the question bank:
    python 03-runner/run_eval.py

What you'll learn:
    - How to batch-run LLM calls across multiple models
    - How to structure eval results for downstream scoring
    - How to handle API errors gracefully in a batch pipeline
"""

import os
import sys
import json
import time
import requests
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
OPENROUTER_BASE_URL = "https://openrouter.ai/api/v1"

# The models we'll evaluate (all free tier)
# Check https://openrouter.ai/models for current free model availability
MODELS = [
    "meta-llama/llama-3.2-3b-instruct:free",
    "mistralai/mistral-7b-instruct:free",
    "google/gemma-2-9b-it:free",
]

# File paths
QUESTIONS_FILE = os.path.join(os.path.dirname(__file__), "..", "02-questions", "questions.json")
RESULTS_DIR = os.path.join(os.path.dirname(__file__), "..", "results")
RAW_RESULTS_FILE = os.path.join(RESULTS_DIR, "raw_results.json")


# ---------------------------------------------------------------------------
# Step 1: Load the question bank
# ---------------------------------------------------------------------------
# TODO: Complete this function.
# It should read questions.json and return the list of question dicts.
#
# The JSON file has this structure:
#   {
#     "metadata": { ... },
#     "questions": [ { "id": 1, "question": "...", ... }, ... ]
#   }
#
# Hint: Use json.load() to parse the file, then return the "questions" list.
# ---------------------------------------------------------------------------

def load_questions(filepath):
    """Load questions from the JSON question bank."""

    # YOUR CODE HERE
    # 1. Open the file and parse JSON
    # 2. Return the "questions" list
    pass


# ---------------------------------------------------------------------------
# Step 2: Call a model via OpenRouter
# ---------------------------------------------------------------------------
# TODO: Complete this function.
# It should send a question to a specific model and return the response.
#
# The OpenRouter API expects:
#   POST https://openrouter.ai/api/v1/chat/completions
#   Headers:
#     Authorization: Bearer <key>
#     Content-Type: application/json
#   Body:
#     {"model": "...", "messages": [{"role": "user", "content": "..."}]}
#
# Return a dict with:
#   - "response": the model's answer text
#   - "duration_seconds": how long the API call took
#   - "error": None if successful, or error message string if failed
#
# Important: Wrap the API call in a try/except! Free-tier models sometimes
# fail or timeout. The eval must continue even if one call fails.
#
# Hint: Use time.time() before and after the request to measure duration.
# ---------------------------------------------------------------------------

def call_model(question_text, model):
    """Send a question to a model via OpenRouter and return the response."""

    start_time = time.time()

    # YOUR CODE HERE
    # 1. POST to f"{OPENROUTER_BASE_URL}/chat/completions"
    # 2. Include the Authorization header and JSON body
    # 3. Parse the response JSON
    # 4. Extract the answer from choices[0]["message"]["content"]
    # 5. Calculate duration
    # 6. Return {"response": answer, "duration_seconds": duration, "error": None}
    #
    # If anything goes wrong (network error, API error, missing fields):
    #   Return {"response": "", "duration_seconds": duration, "error": str(e)}
    pass


# ---------------------------------------------------------------------------
# Step 3: Run all questions through all models
# ---------------------------------------------------------------------------
# TODO: Complete this function.
# It should:
#   1. Loop through each question
#   2. For each question, loop through each model
#   3. Call the model with the question
#   4. Collect results in a list of dicts
#
# Each result dict should contain ALL the question fields PLUS:
#   - "model": which model answered
#   - "response": the model's answer
#   - "duration_seconds": how long it took
#   - "error": None or error message
#
# Print progress as you go — this can take a few minutes!
#
# Hint: Use {**question, "model": model, ...} to merge question fields
# with the new result fields into one dict.
# ---------------------------------------------------------------------------

def run_eval(questions, models):
    """Run every question through every model and collect results."""
    results = []
    total_calls = len(questions) * len(models)
    call_count = 0

    for question in questions:
        for model in models:
            call_count += 1

            # YOUR CODE HERE
            # 1. Print progress: "  [12/60] model_name — question preview..."
            # 2. Call call_model(question["question"], model)
            # 3. Build a result dict combining question fields + model response
            # 4. Append to results
            # 5. Print brief status (success or error)
            pass

    return results


# ---------------------------------------------------------------------------
# Step 4: Save results to JSON
# ---------------------------------------------------------------------------
# TODO: Complete this function.
# It should save the results list to a JSON file so the scoring script
# can read it later.
#
# Hint: Use json.dump() with indent=2 for readable output.
# ---------------------------------------------------------------------------

def save_results(results, filepath):
    """Save raw results to a JSON file."""

    # YOUR CODE HERE
    # 1. Make sure the output directory exists (os.makedirs)
    # 2. Write results to the file as formatted JSON
    pass


# ---------------------------------------------------------------------------
# Main: Put it all together
# ---------------------------------------------------------------------------

def main():
    print("=" * 60)
    print("Eval Runner")
    print(f"Models: {len(MODELS)}")
    for m in MODELS:
        print(f"  - {m}")
    print("=" * 60)

    # Check API key
    if not OPENROUTER_API_KEY:
        print("ERROR: OPENROUTER_API_KEY not set.")
        print("Copy .env.example to .env and add your key.")
        return

    # Load questions
    print("\n1. Loading questions...")
    questions = load_questions(QUESTIONS_FILE)
    if not questions:
        print("   ERROR: No questions loaded! Check the file path.")
        return
    print(f"   Loaded {len(questions)} questions")

    # Run eval
    total_calls = len(questions) * len(MODELS)
    print(f"\n2. Running eval ({total_calls} total API calls)...")
    print("   This may take a few minutes with free-tier models.\n")
    results = run_eval(questions, MODELS)

    # Count successes and failures
    successes = sum(1 for r in results if not r.get("error"))
    failures = sum(1 for r in results if r.get("error"))
    print(f"\n   Done! {successes} successful, {failures} failed")

    # Save results
    print(f"\n3. Saving results to {RAW_RESULTS_FILE}...")
    save_results(results, RAW_RESULTS_FILE)
    print("   Saved!")

    print(f"\nNext step: python 04-scoring/score.py")


if __name__ == "__main__":
    main()
