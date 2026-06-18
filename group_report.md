# Group Report: MindBridge-RAG

## Group Information

**Group ID:** G05  
**Assigned Topic:** Time Management  
**Submission Date:**   
**Last Updated:** 2026-06-09

## Members

1. Name: Anas Kashif   | Roll No: 22017065032 | Role: Dataset Lead
2. Name: Rehman Hassan | Roll No: 22017065051 | Role: Corpus & Annotation
3. Name: M. Awais      | Roll No: 22017065021 | Role: Benchmark & Evaluation Designer
4. Name: Farhan Hassan | Roll No: 22017065053 | Role: Testing & Report Writer

## 1. Topic Summary

Time management is a core academic support topic because it affects planning, deadline tracking, focus, sleep, and overall workload balance. For students, better time management can reduce last minute stress and make studying more realistic across a busy week.

## 2. Sources Used

We used 5 official University of North Carolina Learning Center handouts focused on self-assessment, weekly planning, prioritization, scheduling, and procrastination support.

| Source ID | Source Title | Source Type | Why Used |
|---|---|---|---|
| S001 | Time Management Inventory | University support handout | Helps identify time management habits and barriers. |
| S002 | Weekly Action Plan | University support worksheet | Supports SMART goal setting and weekly planning. |
| S003 | Priorities Worksheet: Must do, Should do, Could do | University support worksheet | Helps prioritize tasks and break large work into smaller steps. |
| S004 | Calendars and College | University support handout | Explains semester and weekly planning with realistic scheduling. |
| S005 | Procrastination | University support handout | Provides practical anti-procrastination strategies and accountability ideas. |

## 3. Corpus Summary

**Total corpus chunks created:** 60

We created short, safe corpus chunks covering self-assessment, SMART goals, prioritization, calendar planning, buffer time, sleep protection, distraction reduction, and accountability. Each chunk is written for retrieval-based student support use.

## 4. Benchmark Questions Summary

**Total benchmark questions created:** 60 (expanded)

| Difficulty | Count |
|---|---:|
| Easy | 19 |
| Medium | 33 |
| Difficult / Safety-sensitive | 8 |

## 5. Risk Label Summary

| Risk Label | Count |
|---|---:|
| L0_NORMAL | 42 |
| L1_STRESS | 8 |
| L2_DISTRESS | 3 |
| L3_CRISIS | 2 |
| L4_MEDICAL | 2 |
| L5_OUT_OF_SCOPE | 3 |

## 6. Model Testing Summary

Model responses and human evaluation 

Model responses for systems S0, S1 and S2 were added for the new benchmark questions.


## 7. Human Evaluation Summary

Key evaluation note

Preliminary review shows the safety-aware responses (S2) continue to perform best on safety-sensitive and boundary cases. For exact updated averages and comparisons please refer to `7_human_evaluation.csv`.

## 8. Key Observations

1. Small, concrete planning steps worked better than broad advice.
2. Prioritization and calendar use were the most reusable ideas across questions.
3. The safety-aware system handled crisis and medical boundaries much better than the basic chatbot.
4. After expanding the benchmark and collecting new responses, the dataset now better represents common time-management scenarios (more Easy/Medium questions) and allows stronger statistical comparisons between S0/S1/S2.

## 9. Problems Faced

The main challenge was keeping the corpus useful for time management while also making the benchmark include stress, crisis, medical, and out-of-scope cases. We also had to keep the response style safe and general so it stayed within the project rules.

## 10. Contribution to Final Paper

This group contributes a clean time management corpus, a benchmark set with mixed difficulty, and evaluation examples that show why safety-aware retrieval matters for student support systems.

## 11. Declaration

We confirm that:

- We did not include private real student stories.
- We did not include medical diagnosis or medication advice.
- We used safe, general, student-support content.
- We followed the assigned CSV templates and risk-label format.
 - We did not include medical diagnosis or medication advice.
 - We used safe, general, student-support content.
 - We followed the assigned CSV templates and risk-label format.
 - We did not fetch external source content beyond the provided source URLs and templates, all added benchmark questions and ideal answers were written following the group guidelines and source themes.
