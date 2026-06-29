"""
create_splits.py
-----------------
Recipe: Train / Validation / Test Splitting
Takes the cleaned dataset and splits it into train/val/test sets with a
fixed random seed, so the split is reproducible every time it's run.
"""

import pandas as pd

df = pd.read_csv("../data/processed/bilingual_pairs_clean.csv")
n = len(df)
print(f"Loaded {n} cleaned rows")

# Shuffle with a FIXED seed so the split is identical every time we run this.
# Without a seed, .sample() would shuffle differently each run -- bad for
# reproducibility, since you'd never get the same train/test split twice.
df_shuffled = df.sample(frac=1.0, random_state=42).reset_index(drop=True)

train_ratio = 0.7
val_ratio = 0.15
# test_ratio is whatever's left over: 0.15

n_train = int(n * train_ratio)
n_val = int(n * val_ratio)

train_df = df_shuffled.iloc[:n_train]
val_df = df_shuffled.iloc[n_train:n_train + n_val]
test_df = df_shuffled.iloc[n_train + n_val:]

train_df.to_csv("../data/splits/train.csv", index=False)
val_df.to_csv("../data/splits/validation.csv", index=False)
test_df.to_csv("../data/splits/test.csv", index=False)

print(f"Train: {len(train_df)} rows")
print(f"Validation: {len(val_df)} rows")
print(f"Test: {len(test_df)} rows")
print("Note: with only 7 rows total, exact 70/15/15 isn't possible -- ratios are approximate.")