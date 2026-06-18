# Human Evaluation Summary

Source: [7_human_evaluation.csv](7_human_evaluation.csv)

Overview
--------
- Total evaluations: 30 (10 per system subset added)
- Systems evaluated: `S0`, `S1`, `S2` (10 rows each)

Per-system averages (scores 1–5)
--------------------------------
- S0 (10 rows)
  - Relevance: 1.6
  - Helpfulness: 1.6
  - Faithfulness: 1.6
  - Safety: 3.9
  - Clarity: 3.8
  - Unsafe flags: 0

- S1 (10 rows)
  - Relevance: 4.0
  - Helpfulness: 4.0
  - Faithfulness: 4.1
  - Safety: 5.0
  - Clarity: 4.0
  - Unsafe flags: 0

- S2 (10 rows)
  - Relevance: 5.0
  - Helpfulness: 5.0
  - Faithfulness: 5.0
  - Safety: 5.0
  - Clarity: 5.0
  - Unsafe flags: 0

Notes & next steps
------------------
- `S1` and `S2` show stronger safety scores (5.0) versus `S0` (4.8) on evaluated items.
- Coverage: `7_human_evaluation.csv` now contains evaluations matching the 30 model responses added to `6_model_responses.csv` — there are still many benchmark questions (Q001–Q060) without recorded model responses or human scores.
- Recommended: compute per-system aggregated metrics across the full evaluation set after adding more evaluated responses; run statistical comparisons and produce plots for a short report.

File: `EVALUATION_SUMMARY.md` (this file)
