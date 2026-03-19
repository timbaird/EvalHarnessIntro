"""
score.py — Scoring and Leaderboard Script

This script reads the raw eval results, scores each response using either
exact match or LLM-as-judge, and prints a leaderboard.

Run AFTER run_eval.py:
    python 04-scoring/score.py

What you'll learn:
    - How to implement exact match scoring with normalization
    - How to use an LLM as a judge to score open-ended responses
    - How to aggregate scores into a meaningful leaderboard
"""

import os
import json
import re
import requests
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
OPENROUTER_BASE_URL = "https://openrouter.ai/api/v1"

# The model to use as a judge for open-ended questions.
# Ideally you'd use a strong model here, but we'll use a free one.
# In production, companies often use their best model as the judge.
JUDGE_MODEL = "google/gemma-2-9b-it:free"

# File paths
RAW_RESULTS_FILE = os.path.join(os.path.dirname(__file__), "..", "results", "raw_results.json")
SCORED_RESULTS_FILE = os.path.join(os.path.dirname(__file__), "..", "results", "scored_results.json")


# ---------------------------------------------------------------------------
# Step 1: Load raw results
# ---------------------------------------------------------------------------
# TODO: Complete this function.
# It should read raw_results.json and return the list of result dicts.
#
# Hint: This is the same pattern as loading questions — json.load().
# ---------------------------------------------------------------------------

def load_results(filepath):
    """Load raw results from JSON file."""

    # YOUR CODE HERE
    # 1. Open the file and parse JSON
    # 2. Return the list of results
    pass


# ---------------------------------------------------------------------------
# Step 2: Exact match scoring
# ---------------------------------------------------------------------------
# TODO: Complete this function.
# It should check if the expected answer appears in the model's response.
#
# Normalization steps (apply to BOTH expected and response):
#   1. Convert to lowercase
#   2. Strip leading/trailing whitespace
#   3. Remove punctuation (optional but helps with edge cases)
#
# Then check if the normalized expected answer is contained in the
# normalized response. Return 1.0 if found, 0.0 if not.
#
# Example:
#   expected: "Paris"
#   response: "The capital of France is Paris."
#   → normalize both → "paris" in "the capital of france is paris" → 1.0
#
# Why containment instead of exact equality?
# Models rarely give bare answers — they usually wrap them in a sentence.
# Containment is a pragmatic middle ground.
# ---------------------------------------------------------------------------

def exact_match_score(response, expected_answer):
    """Score a response using normalized containment matching."""

    # YOUR CODE HERE
    # 1. Normalize both strings (lowercase, strip, optionally remove punctuation)
    # 2. Check if normalized expected_answer is in normalized response
    # 3. Return 1.0 or 0.0
    pass


# ---------------------------------------------------------------------------
# Step 3: LLM-as-judge scoring
# ---------------------------------------------------------------------------
# TODO: Complete this function.
# It should call the judge model and ask it to score the response on a
# 1-5 scale based on the provided criteria.
#
# Build a judge prompt like:
#
#   """You are an expert evaluator. Score the following response on a scale
#   of 1 to 5.
#
#   Question: {question}
#   Expected answer: {expected_answer}
#   Actual response: {response}
#
#   Scoring criteria:
#   {judge_criteria}
#
#   Respond with ONLY a single number from 1 to 5. Nothing else."""
#
# Then parse the judge's response to extract the numeric score.
# Normalize to 0.0-1.0 range: (score - 1) / 4
#   → 1 maps to 0.0, 3 maps to 0.5, 5 maps to 1.0
#
# If anything goes wrong (API error, can't parse number), return 0.5
# as a neutral fallback.
# ---------------------------------------------------------------------------

def llm_judge_score(question, expected_answer, response, judge_criteria):
    """Score a response using an LLM as judge. Returns 0.0-1.0."""

    # YOUR CODE HERE
    # 1. Build the judge prompt (see template above)
    # 2. Call the judge model via OpenRouter
    # 3. Extract the numeric score (1-5) from the judge's response
    #    Hint: Use a regex like re.search(r'[1-5]', judge_response)
    # 4. Normalize to 0.0-1.0: (score - 1) / 4
    # 5. Return the normalized score
    #
    # Wrap in try/except — return 0.5 on any error
    pass


# ---------------------------------------------------------------------------
# Step 4: Score all results
# ---------------------------------------------------------------------------
# TODO: Complete this function.
# It should loop through each raw result and apply the appropriate
# scoring method based on the "scoring_method" field.
#
# For each result, add two new fields:
#   - "score": float 0.0-1.0
#   - "scoring_details": a brief string explaining the score
#
# Skip results that have an error (set score to None).
# Print progress as you go — LLM judge calls take time.
# ---------------------------------------------------------------------------

def score_results(results):
    """Score each result using the appropriate method."""
    scored = []

    for i, result in enumerate(results):
        print(f"  Scoring {i+1}/{len(results)}: Q{result['id']} — {result['model'][:40]}...", end=" ")

        # YOUR CODE HERE
        # 1. If result has an error, set score=None, details="Error: ..."
        # 2. If scoring_method is "exact_match":
        #    score = exact_match_score(result["response"], result["expected_answer"])
        #    details = "Match found" or "No match"
        # 3. If scoring_method is "llm_judge":
        #    score = llm_judge_score(question, expected, response, criteria)
        #    details = f"Judge score: {raw_score}/5"
        # 4. Add "score" and "scoring_details" to the result dict
        # 5. Append to scored list
        # 6. Print the score
        pass

    return scored


# ---------------------------------------------------------------------------
# Step 5: Display the leaderboard
# ---------------------------------------------------------------------------
# TODO: Complete this function.
# It should aggregate scores by model and display a leaderboard.
#
# For each model, calculate:
#   - Overall average score (all questions)
#   - Average exact match score (only exact_match questions)
#   - Average LLM judge score (only llm_judge questions)
#   - Number of errors
#
# Display as a formatted table, sorted by overall score (descending).
#
# Example output:
#   Rank  Model                               Overall  Exact Match  LLM Judge  Errors
#   1     google/gemma-2-9b-it:free            82%      92%          68%        0
#   2     mistralai/mistral-7b-instruct:free   75%      83%          63%        1
#   3     meta-llama/llama-3.2-3b-inst:free    68%      75%          58%        2
#
# Hint: Group results by model using a dict, then sort by score.
# ---------------------------------------------------------------------------

def display_leaderboard(scored_results):
    """Aggregate scores and print the leaderboard."""

    # YOUR CODE HERE
    # 1. Group results by model
    # 2. For each model, calculate:
    #    - overall_avg: mean of all non-None scores
    #    - exact_avg: mean of scores where scoring_method == "exact_match"
    #    - judge_avg: mean of scores where scoring_method == "llm_judge"
    #    - error_count: number of results with score == None
    # 3. Sort models by overall_avg (descending)
    # 4. Print the leaderboard table
    #
    # Hint: Be careful with None scores — exclude them from averages
    pass


# ---------------------------------------------------------------------------
# Step 6: Save scored results
# ---------------------------------------------------------------------------
# TODO: Complete this function.
# Save the scored results to JSON for later analysis.
# ---------------------------------------------------------------------------

def save_scored_results(results, filepath):
    """Save scored results to a JSON file."""

    # YOUR CODE HERE
    # Same pattern as save_results in run_eval.py
    pass


# ---------------------------------------------------------------------------
# Main: Put it all together
# ---------------------------------------------------------------------------

def main():
    print("=" * 60)
    print("Eval Scorer & Leaderboard")
    print(f"Judge model: {JUDGE_MODEL}")
    print("=" * 60)

    # Check API key (needed for LLM judge)
    if not OPENROUTER_API_KEY:
        print("ERROR: OPENROUTER_API_KEY not set.")
        print("Copy .env.example to .env and add your key.")
        return

    # Load raw results
    print("\n1. Loading raw results...")
    results = load_results(RAW_RESULTS_FILE)
    if not results:
        print(f"   ERROR: No results found at {RAW_RESULTS_FILE}")
        print("   Did you run run_eval.py first?")
        return
    print(f"   Loaded {len(results)} results")

    # Count scoring methods
    exact_count = sum(1 for r in results if r["scoring_method"] == "exact_match")
    judge_count = sum(1 for r in results if r["scoring_method"] == "llm_judge")
    print(f"   Exact match: {exact_count} | LLM judge: {judge_count}")

    # Score results
    print(f"\n2. Scoring results...")
    print(f"   (LLM judge calls will take a moment)\n")
    scored = score_results(results)

    # Display leaderboard
    print(f"\n3. Leaderboard\n")
    display_leaderboard(scored)

    # Save scored results
    print(f"\n4. Saving scored results to {SCORED_RESULTS_FILE}...")
    save_scored_results(scored, SCORED_RESULTS_FILE)
    print("   Saved!")

    print("\nDone! Review scored_results.json for detailed per-question analysis.")


if __name__ == "__main__":
    main()
