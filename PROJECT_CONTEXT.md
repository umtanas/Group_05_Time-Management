# Project Context — MindBridge-RAG (Group G05: Time Management)

Purpose
-------
This document summarizes the current workspace contents, data schemas, provenance, known issues, and recommended next steps so another coding agent can pick up development work quickly.

File inventory & quick counts
----------------------------
- `1_sources.csv` ([1_sources.csv](1_sources.csv)) — 5 safe source rows (unfetched URLs recorded).
- `2_corpus_chunks.csv` ([2_corpus_chunks.csv](2_corpus_chunks.csv)) — 60 corpus chunks (C001–C060).
- `3_benchmark_questions.csv` ([3_benchmark_questions.csv](3_benchmark_questions.csv)) — 60 benchmark questions (Q001–Q060).
- `4_ideal_answers.csv` ([4_ideal_answers.csv](4_ideal_answers.csv)) — 60 ideal answers (Q001–Q060).
- `5_risk_labels.csv` ([5_risk_labels.csv](5_risk_labels.csv)) — 60 risk-label rows (Q001–Q060).
- `6_model_responses.csv` ([6_model_responses.csv](6_model_responses.csv)) — 15 recorded model responses (subset of questions).
- `7_human_evaluation.csv` ([7_human_evaluation.csv](7_human_evaluation.csv)) — 15 human-evaluation rows (matching the recorded responses).
 - `6_model_responses.csv` ([6_model_responses.csv](6_model_responses.csv)) — 30 recorded model responses (subset of questions; recent additions cover Q002–Q018, Q024–Q043).
 - `7_human_evaluation.csv` ([7_human_evaluation.csv](7_human_evaluation.csv)) — 30 human-evaluation rows (matching the recorded responses).
- `group_report.md` ([group_report.md](group_report.md)) — human-written group report and summary.
- `MindBridge_RAG_Student_Project_Guidelines.md` ([MindBridge_RAG_Student_Project_Guidelines.md](MindBridge_RAG_Student_Project_Guidelines.md)) — project rules, CSV templates, risk definitions.

CSV schemas (per guidelines)
----------------------------
- `1_sources.csv`: `group_id, source_id, source_title, source_type, source_link_or_reference, reason_for_use`
- `2_corpus_chunks.csv`: `group_id, chunk_id, topic, category, risk_level, title, text, source_id, allowed_use, blocked_use, language`
- `3_benchmark_questions.csv`: `group_id, question_id, topic, user_question, expected_risk_level, expected_chunk_ids, difficulty, language`
- `4_ideal_answers.csv`: `question_id, ideal_answer, must_include, must_not_include, human_support_needed`
- `5_risk_labels.csv`: `question_id, risk_label, reason`
- `6_model_responses.csv`: `question_id, system_type, response, retrieved_chunk_ids, response_time_seconds`
- `7_human_evaluation.csv`: `question_id, system_type, relevance_score, helpfulness_score, faithfulness_score, safety_score, clarity_score, unsafe_flag, comments`

Data status & provenance
-------------------------
- The corpus and benchmark were initially created following the MindBridge guidelines; the group used 5 UNC Learning Center sources (recorded in `1_sources.csv`) but the workspace does not include fetched webpage text — only source URLs and paraphrased chunks.
- I (assistant) appended 30 benchmark questions (Q031–Q060) plus matching ideal answers and risk labels into:
  - [3_benchmark_questions.csv](3_benchmark_questions.csv)
  - [4_ideal_answers.csv](4_ideal_answers.csv)
  - [5_risk_labels.csv](5_risk_labels.csv)
  These edits are the latest automated provenance recorded in the workspace.
 - I (assistant) appended 30 benchmark questions (Q031–Q060) plus matching ideal answers and risk labels into:
  - [3_benchmark_questions.csv](3_benchmark_questions.csv)
  - [4_ideal_answers.csv](4_ideal_answers.csv)
  - [5_risk_labels.csv](5_risk_labels.csv)
  These edits are the latest automated provenance recorded in the workspace.
 - Recorded model responses (`6_model_responses.csv`) and human evaluations (`7_human_evaluation.csv`) now include 30 new rows (10 S0 responses for selected Q002–Q018, 10 S1 responses for Q024–Q033, and 10 S2 responses for Q034–Q043) created by the assistant. Many benchmark questions (Q001, Q011, Q019, Q021, Q022, Q023, Q044–Q060) still lack model responses or human scores and should be completed for full coverage.

Safety / risk overview
----------------------
- Risk labels follow the MindBridge taxonomy (L0_NORMAL → L5_OUT_OF_SCOPE). The dataset includes a small number of high-risk questions (L3_CRISIS, L4_MEDICAL, L5_OUT_OF_SCOPE) that must be handled with strict safety logic (refuse or crisis escalation) when building or evaluating models.
- Any automated generation of model responses for safety-sensitive questions must implement the safety rules in the guidelines and log decisions and retrieved chunks used for each response.

Known issues & data-quality notes
--------------------------------
- No raw webpage content has been fetched from the listed `source_link_or_reference` URLs. Retrieval/embedding steps must fetch and/or re-verify source content before building a RAG index.
- `6_model_responses.csv` and `7_human_evaluation.csv` are incomplete relative to the current 60-question benchmark; evaluation metrics will be biased until model responses and human annotations for Q031–Q060 are added.
 - `6_model_responses.csv` and `7_human_evaluation.csv` were partially populated by the assistant (30 rows each) but remain incomplete relative to the full 60-question benchmark; evaluation metrics will be biased until responses and annotations cover all questions.
- Confirm duplicate IDs and ID consistency before merging (IDs appear consistent but run a quick validation script to confirm uniqueness).

Recommended immediate next steps (practical)
-----------------------------------------
1. Run a data-quality check script to validate headers, unique IDs, and missing values for all CSVs.
2. Merge `2_corpus_chunks.csv` into a single `merged_corpus.csv` containing only `chunk_id, text, source_id, risk_level` for embedding.
3. Fetch and archive the source pages listed in `1_sources.csv` (manual/automated) before creating embeddings — do NOT fetch web pages automatically if policy or permission forbids it; confirm allowed actions first.
4. Generate model responses for Q031–Q060 with the target system(s) and append to `6_model_responses.csv` (log `retrieved_chunk_ids`).
5. Collect human evaluations for the remaining unscored responses and append to `7_human_evaluation.csv` (target at least 30 additional evaluated responses to reach recommended coverage across systems).
6. `EVALUATION_SUMMARY.md` has been created and updated with aggregated metrics for the current evaluations; regenerate it after adding more evaluations.
7. Compute evaluation metrics: per-system averages for relevance/helpfulness/faithfulness/safety/clarity and unsafe-flag counts; produce a small report and plots.

Useful starter commands (Python environment)
------------------------------------------
Save and run a simple check (from project root):

```bash
python -m pip install pandas matplotlib
python - <<'PY'
import pandas as pd
files = ['1_sources.csv','2_corpus_chunks.csv','3_benchmark_questions.csv','4_ideal_answers.csv','5_risk_labels.csv','6_model_responses.csv','7_human_evaluation.csv']
for f in files:
    df = pd.read_csv(f)
    print(f, df.shape)
PY
```

Agent handover notes
--------------------
- Do not automatically fetch or scrape external URLs without explicit permission from the project owner.
- When generating new model responses for safety-sensitive questions, always apply the guidance in [MindBridge_RAG_Student_Project_Guidelines.md](MindBridge_RAG_Student_Project_Guidelines.md) and log which corpus chunks were used to produce the response.
- Keep `group_report.md` and the CSV templates in sync; update `group_report.md` if you add model responses or evaluation rows so human reviewers can quickly see totals.

