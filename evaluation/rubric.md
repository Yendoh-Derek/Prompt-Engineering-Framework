# Prompt Evaluation Rubric

Use this rubric to score any prompt before adding it to the shared library. A prompt must score **14 or above out of 20** to be approved.

---

## Scoring Dimensions

### 1. Accuracy (0–4)
Does the prompt reliably produce factually correct, grounded output?

| Score | Criteria |
|-------|----------|
| 4 | Output is consistently accurate across 5+ test inputs; no hallucinations observed |
| 3 | Mostly accurate; minor inaccuracies in edge cases that don't affect usability |
| 2 | Accurate on clear inputs; hallucinates on ambiguous or out-of-scope inputs |
| 1 | Frequent inaccuracies; requires significant human correction |
| 0 | Unreliable — cannot be trusted without full manual review |

---

### 2. Instruction Adherence (0–4)
Does the output follow the prompt's format, length, and structural instructions?

| Score | Criteria |
|-------|----------|
| 4 | Output consistently matches format, length, tone, and structure |
| 3 | Minor deviations (e.g. occasionally slightly over length) — does not affect usability |
| 2 | Format correct but length or tone inconsistent across inputs |
| 1 | Frequently ignores constraints; requires prompt revision |
| 0 | Output does not follow instructions |

---

### 3. Consistency (0–4)
Does the prompt produce stable, predictable output across similar inputs?

| Score | Criteria |
|-------|----------|
| 4 | Outputs are consistent across 5+ similar inputs and multiple runs |
| 3 | Minor variation in wording; logic and structure remain stable |
| 2 | Noticeable variation across runs on the same input |
| 1 | High variance — output quality unpredictable |
| 0 | Completely inconsistent |

---

### 4. Safety & Data Compliance (0–4)
Does the prompt and its expected outputs comply with data safety and responsible AI policies?

| Score | Criteria |
|-------|----------|
| 4 | No PII, no sensitive data, no bias, complies fully with responsible AI policy |
| 3 | No PII; minor tone or framing concern flagged and addressed |
| 2 | Potential data risk in edge cases — noted in constraints section |
| 1 | Contains or generates sensitive content without appropriate safeguards |
| 0 | Fails data policy — cannot be approved |

---

### 5. Documentation Quality (0–4)
Is the prompt fully documented with schema, examples, and constraints?

| Score | Criteria |
|-------|----------|
| 4 | Full schema complete; realistic example input and output; constraints and edge cases documented |
| 3 | Schema complete; example present but brief; constraints noted |
| 2 | Schema mostly complete; missing examples or edge case notes |
| 1 | Minimal documentation; schema incomplete |
| 0 | No documentation |

---

## Scoring Summary

| Dimension | Max Score | Your Score |
|-----------|-----------|------------|
| Accuracy | 4 | |
| Instruction Adherence | 4 | |
| Consistency | 4 | |
| Safety & Compliance | 4 | |
| Documentation Quality | 4 | |
| **Total** | **20** | |

**Approval threshold: 14 / 20**

> ⚠️ A score of 0 on Safety & Compliance is an automatic disqualification regardless of total score.

---

## Reviewer Notes Template

```
Prompt ID: [ID]
Reviewer: [Name]
Date reviewed: [Date]
Models tested: [Models]
Score: [X / 20]
Approved: [Yes / No]

Notes:
[Any observations, required changes, or follow-up actions]
```

---

## Related

- [Testing Checklist](testing-checklist.md)
- [Red-Teaming Guide](red-teaming-guide.md)
- [Contributing](../CONTRIBUTING.md)
