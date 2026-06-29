"""
analyze_with_sql.py
---------------------
Recipe: SQL-Based Pipeline Analytics
Loads cleaned + scored data into a local SQLite database and runs SQL
(joins, aggregation, window functions) to report on pipeline health.
SQLite needs no server -- same SQL would work nearly unchanged on Postgres.
"""

import sqlite3
import pandas as pd

conn = sqlite3.connect("../data/processed/pipeline.db")

clean = pd.read_csv("../data/processed/bilingual_pairs_clean.csv")
scored = pd.read_csv("../evaluation/sample_scored_pairs.csv")
clean.to_sql("clean_pairs", conn, if_exists="replace", index=False)
scored.to_sql("scored_pairs", conn, if_exists="replace", index=False)
print(f"Loaded {len(clean)} clean_pairs and {len(scored)} scored_pairs into SQLite")

print("\n--- Average scores per source_lang (GROUP BY + aggregation) ---")
q1 = """
    SELECT source_lang, COUNT(*) AS num_pairs,
           ROUND(AVG(accuracy), 2) AS avg_accuracy
    FROM clean_pairs c
    JOIN scored_pairs s ON c.source_text = s.source_text
    GROUP BY source_lang;
"""
print(pd.read_sql_query(q1, conn).to_string(index=False))

print("\n--- Rank pairs by accuracy (window function) ---")
q2 = """
    SELECT pair_id, source_text, accuracy,
           RANK() OVER (ORDER BY accuracy DESC) AS accuracy_rank
    FROM scored_pairs;
"""
print(pd.read_sql_query(q2, conn).to_string(index=False))

conn.close()
print("\nDatabase saved at data/processed/pipeline.db")