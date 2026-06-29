# Translation Quality Evaluation Rubric

Each translation pair is scored 1-5 on three dimensions by a human reviewer.

## 1. Accuracy (does it mean the same thing?)
5 = fully accurate · 3 = mostly right, one detail off · 1 = wrong/unrelated meaning

## 2. Fluency (does it read naturally?)
5 = reads natively · 3 = understandable but stiff/literal · 1 = broken/incomprehensible

## 3. Cultural Appropriateness
5 = well localized · 3 = acceptable but literal · 1 = inappropriate/offensive

## Pass/Fail Gate
A pair **passes** only if: Accuracy >= 4 AND Fluency >= 3 AND Cultural >= 3.
Anything below this is routed back for human correction, not discarded --
low-resource language data is too valuable to throw away.

## Safety flag
Separately, any pair containing PII, hate speech, or unsafe instructions is
marked `safety_flag = true` and excluded regardless of its scores above.