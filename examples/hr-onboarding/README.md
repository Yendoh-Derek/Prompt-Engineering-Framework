# HR Onboarding Worked Example

## Overview
This example shows how a hiring team can turn a role briefing into a job description and interview guide using prompt templates.

## Organisation Context
A mid-sized SaaS company needs to scale hiring for customer-facing roles while keeping interviews consistent and aligned to business needs.

## Pipeline
```
Role briefing
       │
       ▼
[Step 1] Job description generation
       │
       ▼
[Step 2] Interview question creation
       │
       ▼
[Step 3] Interview plan summary
```

## Step-by-Step Walkthrough

### Input — Role Briefing

```
Role: Customer Success Manager
Focus: Onboard enterprise customers, reduce churn, and improve adoption.
Experience: 3-5 years in SaaS customer success.
Key skills: account management, stakeholder communication, cross-functional collaboration.
```

### Step 1 — Job Description Generation
The prompt uses `../../prompt-library/hr/job-description-generator.md` to turn the role briefing into a structured job description with overview, responsibilities, and qualifications.

### Step 2 — Interview Question Creation
The prompt uses `../../prompt-library/hr/interview-question-builder.md` to generate technical, behavioural, and scenario-based interview questions tailored to the role.

### Step 3 — Interview Plan Summary
The prompt uses `../../prompt-library/hr/interview-plan-summary.md` to produce a concise interview plan describing focus areas, evaluation criteria, and recommended interview structure.

## Example Outputs

```
Job Description Overview: Manage onboarding and adoption for enterprise customers, ensuring customer success and retention.

Interview Questions: 10 questions covering customer onboarding, churn prevention, data-driven outcomes, and stakeholder communication.

Interview Plan Summary: Focus on experience with enterprise accounts, collaboration across product and sales, and ability to manage escalations.
```

## Implementation Notes
This example reuses HR prompt templates from the library and shows how hiring teams can create repeatable onboarding workflows. See `pipeline.py` for the implementation details.
