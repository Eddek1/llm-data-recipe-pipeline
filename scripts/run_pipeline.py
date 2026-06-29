"""
run_pipeline.py
-----------------
Runs the full recipe end to end, in order: clean -> split -> SQL analysis -> evaluation.
"""

import subprocess
import sys

steps = ["clean_pairs.py", "create_splits.py", "analyze_with_sql.py", "score_evaluations.py"]

for step in steps:
    print(f"\n>>> Running {step}")
    result = subprocess.run([sys.executable, step])
    if result.returncode != 0:
        print(f"FAILED at {step}, stopping.")
        sys.exit(1)

print("\nPipeline complete.")