"""
score_evaluations.py
---------------------
Recipe: Evaluation Scoring
Applies the pass/fail gate from evaluation/translation_rubric.md to
human-reviewed scores, producing a consistent, auditable decision per pair.
"""

import pandas as pd

ACCURACY_MIN = 4
FLUENCY_MIN = 3
CULTURAL_MIN = 3


def apply_gate(row):
    if row["safety_flag"]:
        return "FAIL_SAFETY"
    if (row["accuracy"] >= ACCURACY_MIN
            and row["fluency"] >= FLUENCY_MIN
            and row["cultural_appropriateness"] >= CULTURAL_MIN):
        return "PASS"
    return "FAIL_QUALITY"


df = pd.read_csv("../evaluation/sample_scored_pairs.csv")
print(f"Loaded {len(df)} scored pairs")

# Apply the rubric's decision rule the SAME way every time -- this is the
# whole point of writing the rule down in the rubric doc first, then coding
# it once here, instead of every reviewer deciding "pass" by eye.
df["result"] = df.apply(apply_gate, axis=1)

total = len(df)
passed = (df["result"] == "PASS").sum()
print(f"\nPass rate: {passed}/{total} ({passed/total*100:.0f}%)")
print(f"\nAverage scores: accuracy={df['accuracy'].mean():.2f}, "
      f"fluency={df['fluency'].mean():.2f}, "
      f"cultural={df['cultural_appropriateness'].mean():.2f}")

failing = df[df["result"] != "PASS"]
print(f"\nPairs routed back for human correction: {failing['pair_id'].tolist()}")

df.to_csv("../evaluation/evaluation_report.csv", index=False)
print("\nFull results written to evaluation/evaluation_report.csv")
print()
print(df[["pair_id", "source_text", "accuracy", "fluency", "cultural_appropriateness", "result"]].to_string())