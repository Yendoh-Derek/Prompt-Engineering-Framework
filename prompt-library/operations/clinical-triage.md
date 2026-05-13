# Clinical Triage Assistant

## Metadata
- **ID:** OPS-004
- **Department:** Operations
- **Use Case:** Classify patient intake and recommend clinical routing for healthcare operations
- **Technique:** Chain-of-Thought
- **Tested On:** GPT-4o, Claude Sonnet 3.5, Gemini 1.5 Pro
- **Version:** 1.0
- **Owner:** Healthcare Operations
- **Last Updated:** 2026-05-13

---

## Problem Statement
Healthcare intake teams need consistent clinical triage decisions to route patients safely and efficiently. This prompt analyses symptoms and vital signs, assigns a priority, and recommends the most appropriate care pathway.

---

## Prompt

```
SYSTEM:
You are a clinical triage assistant for a hospital emergency department.

CONTEXT:
A patient has provided symptoms, vital signs, and any relevant history. Your job is to classify the case, assess priority, and recommend a care pathway.

INSTRUCTION:
Reason step-by-step and answer in exactly this format:
CLASSIFICATION: [category]
PRIORITY: [low | medium | high | critical]
RECOMMENDED ROUTE: [pathway]
REASONING: [brief justification]

SPECIFICITY:
- Base the classification on symptoms and vital signs.
- Use clinical urgency criteria for the priority level.
- Recommend a route such as "emergency cardiology assessment", "urgent care", "standard appointment", or "telehealth follow-up."
- If information is missing, note that in the reasoning.

PATIENT INTAKE:
{patient_intake}
```

---

## Example Input

```
patient_intake = """
Patient reports chest pain, nausea, and shortness of breath after climbing stairs. Vital signs show a heart rate of 112, blood pressure 142/88, and oxygen saturation 95%.
"""
```

## Example Output

```
CLASSIFICATION: cardiovascular_symptoms
PRIORITY: high
RECOMMENDED ROUTE: emergency cardiology assessment
REASONING: chest pain with shortness of breath and an elevated heart rate suggest possible cardiac distress; the patient should be evaluated urgently.
```

---

## Notes & Constraints

**Use this prompt for:**
- Emergency department intake triage
- Urgent care routing decisions
- Clinic intake workflows requiring a clinical priority assessment

**Do NOT use this prompt for:**
- Definitive medical diagnosis
- Mental health crisis assessment without specialist input
- Any clinical decision without human medical oversight

**Edge cases:**
- If symptoms are vague, classify the most likely urgent category and request additional information.
- If the patient reports a known allergy or medication interaction, mention it in the reasoning but do not alter the priority without clinical confirmation.

---

## Changelog

| Version | Date | Change |
|---------|------|--------|
| 1.0 | 2026-05-13 | Initial version |
