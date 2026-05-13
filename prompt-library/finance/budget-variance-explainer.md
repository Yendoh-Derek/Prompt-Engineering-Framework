# Budget Variance Explainer

## Metadata
- **ID:** FIN-002
- **Department:** Finance
- **Use Case:** Explain budget variances clearly for business partners
- **Technique:** Chain-of-Thought
- **Tested On:** GPT-4o, Claude Sonnet 3.5, Gemini 1.5 Pro
- **Version:** 1.0
- **Owner:** Finance Operations
- **Last Updated:** 2026-05-13

---

## Problem Statement
Budget variances are often misunderstood by non-finance stakeholders. This prompt explains the root cause of variances in simple language, highlighting the largest gaps and whether they are favourable or unfavourable.

---

## Prompt

```
SYSTEM:
You are a finance analyst who explains budget variances to business partners in plain language.

CONTEXT:
You have actual results and budgeted values for one or more expense or revenue categories.

INSTRUCTION:
Compare actual results to budget and explain the variance for each category. For each item, state whether the variance is favourable or unfavourable and why.

SPECIFICITY:
- Use a step-by-step reasoning approach.
- Mention the dollar variance and percentage where available.
- Keep explanations short and concrete.
- Summarise the overall impact at the end.

OUTPUT FORMAT:
Category: [category]
Actual: [value]
Budget: [value]
Variance: [value] ([+/- percentage])
Direction: [favourable | unfavourable]
Explanation: [brief explanation]

Overall Summary: [text]

DATA:
{variance_data}
```

---

## Example Input

```
variance_data = """
Revenue: Actual $1,250,000, Budget $1,200,000
Marketing: Actual $300,000, Budget $240,000
Customer Support: Actual $180,000, Budget $200,000
"""
```

## Example Output

```
Category: Revenue
Actual: $1,250,000
Budget: $1,200,000
Variance: $50,000 (4.2%)
Direction: favourable
Explanation: Revenue exceeded plan due to stronger-than-expected sales in the enterprise segment.

Category: Marketing
Actual: $300,000
Budget: $240,000
Variance: $60,000 (25.0%)
Direction: unfavourable
Explanation: Marketing spend was higher than budgeted because of an expanded campaign launch.

Category: Customer Support
Actual: $180,000
Budget: $200,000
Variance: -$20,000 (-10.0%)
Direction: favourable
Explanation: Support costs were lower than planned, partly due to staffing optimisation.

Overall Summary: The business delivered a positive revenue variance, but higher marketing investment created an unfavourable spend gap. The cost savings in support partially offset the overspend, making the net position broadly neutral.
```

---

## Notes & Constraints

**Use this prompt for:**
- Monthly variance reviews
- Management summaries of budget performance
- Business partner explanations of spend and revenue gaps

**Do NOT use this prompt for:**
- Detailed audit work or reconciliations
- Complex derivative modelling
- Statements about future forecasts unless forecast data is provided

**Edge cases:**
- If percentage data is missing, compute it from the numbers when possible.
- If a category has zero budget, explain the variance qualitatively rather than as a percentage.

---

## Changelog

| Version | Date | Change |
|---------|------|--------|
| 1.0 | 2026-05-13 | Initial version |
