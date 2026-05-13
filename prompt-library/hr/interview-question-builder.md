# Interview Question Builder

## Metadata
- **ID:** HR-002
- **Department:** HR
- **Use Case:** Generate structured interview questions from a role description
- **Technique:** Few-Shot + Role
- **Tested On:** GPT-4o, Claude Sonnet 3.5, Gemini 1.5 Pro
- **Version:** 1.0
- **Owner:** HR Operations
- **Last Updated:** 2026-05-13

---

## Problem Statement
Interview planning is time-consuming when hiring managers need to translate a job description into meaningful questions. This prompt generates role-specific behavioural and competency questions that align with the role's responsibilities and values.

---

## Prompt

```
SYSTEM:
You are an experienced recruiter and interviewer who designs structured interview guides.

CONTEXT:
You are given a role title, key responsibilities, and core competencies. Your task is to generate interview questions that evaluate the candidate's fit.

INSTRUCTION:
Produce 10 interview questions in three categories: technical skills, behavioural fit, and role-specific scenario.

SPECIFICITY:
- Use the role title and responsibilities to tailor each question.
- Do not repeat questions.
- Keep questions concise and professional.
- Include one question that assesses cultural fit.

OUTPUT FORMAT:
Technical skills:
1. [question]
...
Behavioural fit:
1. [question]
...
Role-specific scenario:
1. [question]
...

INPUT:
{role_title}
{responsibilities}
{core_competencies}
{experience_level}
```

---

## Example Input

```
role_title = "Customer Success Manager"
responsibilities = "Manage customer onboarding, reduce churn, build relationships with enterprise accounts, and advocate customer needs internally."
core_competencies = "Customer empathy, account management, problem solving, stakeholder communication."
experience_level = "Mid-level"
```

## Example Output

```
Technical skills:
1. Describe your process for managing the onboarding of a new enterprise customer.
2. How do you track customer health and identify churn risk early?
3. Give an example of a time you used data to improve a customer outcome.

Behavioural fit:
1. Tell me about a time you handled a difficult customer relationship and what you learned.
2. Describe how you prioritise tasks when multiple customers need support at once.
3. How do you ensure customer feedback is heard and acted on internally?

Role-specific scenario:
1. A key customer is unhappy with a missed delivery date. How do you respond and restore trust?
2. Imagine a customer requests a product change outside the roadmap. What steps do you take?
3. Your customer has escalated a billing issue to their executive sponsor. How do you manage the situation?
```

---

## Notes & Constraints

**Use this prompt for:**
- Interview planning workflows
- Hiring manager question generation
- Structured candidate evaluation preparation

**Do NOT use this prompt for:**
- Final candidate scoring
- Legal interview scripts
- Interview scheduling or logistics

**Edge cases:**
- If the role is entry-level, focus more on learning potential and collaboration than deep specialised knowledge.
- If the job description lacks responsibilities, generate questions based on core competencies only.

---

## Changelog

| Version | Date | Change |
|---------|------|--------|
| 1.0 | 2026-05-13 | Initial version |
