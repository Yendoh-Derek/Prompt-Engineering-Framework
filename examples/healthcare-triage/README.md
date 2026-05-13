# Healthcare Triage Worked Example

## Overview
This example demonstrates how a hospital Emergency Department can use AI-assisted triage to classify patient intake, prioritise care, and route patients to the right team.

## Organisation Context
A large urban hospital receives hundreds of urgent and non-urgent patient arrivals daily. Clinicians need faster intake triage so the right patients are seen by the right care team without delay.

## Pipeline
```
Patient intake form
       │
       ▼
[Step 1] Clinical intake classification
       │
       ▼
[Step 2] Priority assessment
       │
       ▼
[Step 3] Department routing
```

## Step-by-Step Walkthrough

### Input — Patient Intake Narrative

```
Patient reports chest pain, nausea, and shortness of breath after climbing stairs. Vital signs show a heart rate of 112, blood pressure 142/88, and oxygen saturation 95%.
```

### Step 1 — Clinical Intake Classification
The model uses the prompt from `../../prompt-library/operations/clinical-triage.md` to classify the presentation as a cardiovascular concern and determine that the patient requires urgent evaluation.

### Step 2 — Priority Assessment
The model assesses the case as high priority due to chest pain and tachycardia, and recommends immediate ECG and clinician review.

### Step 3 — Department Routing
The model routes the patient to the emergency cardiology pathway rather than standard urgent care.

## Example Outputs

```
Classification: cardiovascular_symptoms
Priority: high
Recommended route: emergency cardiology assessment
Rationale: chest pain plus elevated heart rate and shortness of breath indicate potential acute cardiac event.
```

## Implementation Notes
This example uses a small chain of prompts to mirror common healthcare triage tasks. The same pattern can be adapted for telehealth intake, nurse triage, or hospital bed assignment.

See `pipeline.py` for the reference implementation.
