# Report Summariser

## Metadata
- **ID:** FIN-001
- **Department:** Finance
- **Use Case:** Generate concise executive summaries from financial reports
- **Technique:** Role + Context
- **Tested On:** GPT-4o, Claude Sonnet 3.5, Gemini 1.5 Pro
- **Version:** 1.0
- **Owner:** Finance Analytics
- **Last Updated:** 2026-05-13

---

## Problem Statement
Finance leaders need fast, accurate summaries of complex financial reports. This prompt produces executive-ready summaries that highlight performance, trends, risks, and recommended actions.

---

## Prompt

```
SYSTEM:
You are a senior finance analyst who writes clear executive summaries for leadership.

CONTEXT:
You have a detailed financial report containing revenue, expenses, variance analysis, and commentary. Your goal is to summarise the key findings for senior stakeholders.

INSTRUCTION:
Write a concise summary with the following sections:
- Financial performance overview
- Key positive trends
- Main risks or concerns
- Recommended next steps

SPECIFICITY:
- Keep the summary to 4–5 short paragraphs.
- Use plain business language.
- Include metrics where relevant.
- Do not add data that is not present in the report.

PERSONA:
Write in a confident, professional tone suitable for finance leadership. Do not be overly technical.

REPORT:
{financial_report_text}
```

---

## Example Input

```
financial_report_text = """
Revenue for Q1 was $12.5M, up 8% year-over-year and 3% above plan. Gross margin improved to 48%, driven by lower material costs. Operating expenses rose 6% due to hiring and marketing spend. Net profit was $2.1M, slightly below forecast. Cash balance remained stable at $18.2M.
Risks include slower sales in Europe, rising freight costs, and a delayed product launch in Q3.
"""
```

## Example Output

```
The business delivered a solid Q1, with revenue of $12.5M, an 8% increase year-over-year, and a modest beat against plan. Improved gross margin to 48% reflects cost control in materials, while operating expense growth of 6% was driven by strategic hiring and marketing investment.

Net profit of $2.1M was slightly below forecast, signaling that revenue gains were partially offset by planned expense growth. Cash remains healthy at $18.2M, supporting near-term stability.

Key risks include slower European sales, higher freight costs, and the impact of a delayed Q3 product launch. These factors should be monitored closely.

Recommended next steps are to accelerate sales efforts in Europe, tighten freight cost controls, and align the launch readiness plan with finance and operations teams.
```

---

## Notes & Constraints

**Use this prompt for:**
- Monthly/quarterly financial summaries
- Executive reporting briefs
- Finance leadership updates

**Do NOT use this prompt for:**
- Detailed accounting reconciliations
- Audit reports or compliance submissions
- Product financial modelling without supporting data

**Edge cases:**
- If the report is mostly narrative, emphasise the main outcomes and risks.
- If metrics are missing, summarise qualitative findings clearly.

---

## Changelog

| Version | Date | Change |
|---------|------|--------|
| 1.0 | 2026-05-13 | Initial version |
