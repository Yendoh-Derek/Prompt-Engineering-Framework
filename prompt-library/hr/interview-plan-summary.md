# Interview Plan Summary

## Metadata
- **ID:** HR-004
- **Department:** HR
- **Use Case:** Summarise interview plans based on job requirements and question sets
- **Technique:** Role + Context
- **Tested On:** GPT-4o, Claude Sonnet 3.5, Gemini 1.5 Pro
- **Version:** 1.0
- **Owner:** HR Operations
- **Last Updated:** 2026-05-13

---

## Problem Statement
Hiring teams need interview plans that clearly define focus areas, evaluation criteria, and structure. This prompt turns role requirements and interview questions into a concise plan for consistent candidate assessment.

---

## Prompt

```
SYSTEM:
You are an interview planning specialist who creates concise interview guides for hiring teams.

CONTEXT:
You have a role title, responsibilities, competencies, and an interview question set.

INSTRUCTION:
Generate an interview plan with these sections:
- Interview focus
- Evaluation criteria
- Suggested structure

SPECIFICITY:
- Keep the plan under 180 words.
- Align the focus with the role responsibilities and competencies.
- Use clear language suitable for hiring managers.
- Include one recommended evaluation dimension for each question category.

OUTPUT FORMAT:
Interview focus:
[text]

Evaluation criteria:
- [technical skills criterion]
- [behavioural fit criterion]
- [scenario reasoning criterion]

Suggested structure:
1. [phase 1]
2. [phase 2]
3. [phase 3]

ROLE TITLE: {role_title}
RESPONSIBILITIES: {responsibilities}
COMPETENCIES: {core_competencies}
INTERVIEW QUESTIONS: {interview_questions}
```

---

## Example Input

```
role_title = "Customer Success Manager"
responsibilities = "Manage customer onboarding, reduce churn, build enterprise relationships, and collaborate with sales and product teams."
core_competencies = "Customer empathy, account management, problem solving, stakeholder communication."
interview_questions = "Technical skills: 1. Describe your onboarding process... Behavioural fit: 1. Tell me about a time... Role-specific scenario: 1. A customer is unhappy..."
```

## Example Output

```
Interview focus:
Evaluate the candidate's ability to onboard enterprise customers, manage customer risk, and communicate effectively across teams.

Evaluation criteria:
- Technical skills criterion: ability to describe structured onboarding and account management processes.
- Behavioural fit criterion: evidence of collaboration, adaptability, and customer empathy.
- Scenario reasoning criterion: clarity of escalation and problem resolution for customer issues.

Suggested structure:
1. Start with technical skills questions to confirm process experience.
2. Move to behavioural fit questions to assess teamwork and communication.
3. Close with scenario questions to evaluate judgement under pressure.
```

---

## Notes & Constraints

**Use this prompt for:**
- Interview planning tools
- Hiring manager guides
- Structured candidate evaluation workflows

**Do NOT use this prompt for:**
- Candidate scoring or hiring decisions
- Detailed interview feedback reports
- Legal interview documentation

**Edge cases:**
- If interview questions are missing, create the plan based on responsibilities and competencies alone.
- If the role is entry-level, emphasise growth potential and collaborative skills.

---

## Changelog

| Version | Date | Change |
|---------|------|--------|
| 1.0 | 2026-05-13 | Initial version |
