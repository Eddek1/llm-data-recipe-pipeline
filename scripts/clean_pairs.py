"""
clean_pairs.py
--------------
Recipe: Bilingual Pair Cleaning
Loads raw bilingual sentence pairs, drops missing data, removes exact
duplicates, flags near-duplicates for human review, and writes a cleaned CSV.
"""

import re
import pandas as pd


def normalize_for_comparison(text):
    """Lowercase, collapse whitespace, strip punctuation -- used ONLY for
    comparing rows to each other. We never overwrite the real text with this."""
    if not isinstance(text, str):
        return ""
    text = text.lower().strip()
    text = re.sub(r"\s+", " ", text)
    text = re.sub(r"[^\w\s]", "", text)
    return text


# 1. Load
df = pd.read_csv("../data/raw/bilingual_pairs_raw.csv")
print(f"Loaded {len(df)} rows")

# 2. Drop rows missing source or target text
before = len(df)
df = df.dropna(subset=["source_text", "target_text"])
print(f"Dropped {before - len(df)} rows with missing text. {len(df)} rows remain.")

# 3. Remove EXACT duplicates only
before = len(df)
df = df.drop_duplicates(subset=["source_text", "target_text"])
print(f"Dropped {before - len(df)} exact duplicate rows. {len(df)} rows remain.")

# 4. Flag near-duplicates (same normalized text, different casing/punctuation)
#    instead of deleting them -- a human reviewer should decide, not the script.
df["normalized_source"] = df["source_text"].apply(normalize_for_comparison)
df["is_near_duplicate"] = df["normalized_source"].duplicated(keep=False)
# keep=False marks ALL rows that share a normalized value, not just the 2nd+ one

near_dupe_count = df["is_near_duplicate"].sum()
print(f"Flagged {near_dupe_count} rows as near-duplicates for human review.")

# 5. Clean up: drop the helper column, keep is_near_duplicate as the useful flag
df = df.drop(columns=["normalized_source"])

# 6. Write cleaned output
df.to_csv("../data/processed/bilingual_pairs_clean.csv", index=False)
print(f"Wrote {len(df)} cleaned rows to data/processed/bilingual_pairs_clean.csv")
print()
print(df[["id", "source_text", "is_near_duplicate"]].to_string())