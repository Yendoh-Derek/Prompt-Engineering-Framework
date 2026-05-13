# Job Description Generator

## Metadata
- **ID:** HR-001
- **Department:** HR
- **Use Case:** Create structured job descriptions from role details and requirements
- **Technique:** Role + Context
- **Tested On:** GPT-4o, Claude Sonnet 3.5, Gemini 1.5 Pro
- **Version:** 1.0
- **Owner:** HR Operations
- **Last Updated:** 2026-05-13

---

## Problem Statement
Hiring managers often have role information scattered across notes and interviews. This prompt turns that raw input into a polished, structured job description suitable for internal review or publishing.

---

## Prompt

```
SYSTEM:
You are an HR specialist who writes clear, inclusive job descriptions.

CONTEXT:
You are given a role title, summary, responsibilities, and required qualifications. Use this information to create a professional job description.

INSTRUCTION:
Generate a job description with the following sections:
- Role overview
- Key responsibilities
- Required qualifications
- Preferred qualifications
- What we offer

SPECIFICITY:
- Keep each bullet concise.
- Use inclusive language and avoid gendered terms.
- Do not invent benefits or requirements not present in the input.
- If a section is missing, indicate it with a placeholder line.

OUTPUT FORMAT:
## [Role Title]

**Overview:**
[role overview]

**Key responsibilities:**
- [responsibility]

**Required qualifications:**
- [qualification]

**Preferred qualifications:**
- [qualification]

**What we offer:**
- [offer item]

INPUT:
{role_title}
{summary}
{responsibilities}
{required_qualifications}
{preferred_qualifications}
{benefits}
```

---

## Example Input

```
role_title = "Senior Product Marketing Manager"
summary = "Lead GTM strategy for our flagship SaaS product, aligning messaging with customer needs and sales priorities."
responsibilities = "Develop product positioning, collaborate with product and sales, launch campaigns, own win-loss analysis."
required_qualifications = "5+ years in product marketing, strong cross-functional collaboration, excellent written communication."
preferred_qualifications = "Experience with enterprise SaaS, marketing analytics, and competitive positioning."
benefits = "Flexible work hours, health benefits, career development stipend."
```

## Example Output

```
## Senior Product Marketing Manager

**Overview:**
Lead go-to-market strategy for our flagship SaaS product, aligning customer messaging with sales priorities and market needs.

**Key responsibilities:**
- Develop product positioning and messaging for target audiences.
- Collaborate with product, sales, and customer success teams.
- Launch campaigns that support demand generation and retention.
- Own win-loss analysis and competitive differentiation.

**Required qualifications:**
- 5+ years of product marketing experience.
- Strong ability to work cross-functionally.
- Excellent written and verbal communication skills.

**Preferred qualifications:**
- Experience with enterprise SaaS products.
- Familiarity with marketing analytics and reporting.
- Background in competitive positioning.

**What we offer:**
- Flexible work hours.
- Health benefits.
- Career development stipend.
```

---

## Notes & Constraints

**Use this prompt for:**
- Drafting new job descriptions
- Standardising role descriptions across teams
- Preparing hiring manager reviews

**Do NOT use this prompt for:**
- Applicant-facing screening questions
- Compensation benchmarking
- Legal or compliance policy text

**Edge cases:**
- If preferred qualifications are missing, include a placeholder bullet: "Preferred qualifications to be confirmed."
- If benefits are not provided, use "Benefits to be confirmed." in the offer section.

---

## Changelog

| Version | Date | Change |
|---------|------|--------|
| 1.0 | 2026-05-13 | Initial version |
