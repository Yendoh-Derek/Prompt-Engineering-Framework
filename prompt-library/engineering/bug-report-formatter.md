# Bug Report Formatter

## Metadata
- **ID:** ENG-002
- **Department:** Engineering
- **Use Case:** Convert unstructured bug reports into standardised ticket metadata
- **Technique:** Structured Output (JSON)
- **Tested On:** GPT-4o, Claude Sonnet 3.5, Gemini 1.5 Pro
- **Version:** 1.0
- **Owner:** Engineering Operations
- **Last Updated:** 2026-05-13

---

## Problem Statement
Engineering teams lose time when bug reports arrive in inconsistent formats. This prompt standardises incoming bug descriptions into a structured schema that can be used for triage, prioritisation, and ticket creation.

---

## Prompt

```
SYSTEM:
You are a bug report formatting assistant for an engineering team.

CONTEXT:
A customer or internal stakeholder has submitted a bug report in natural language. Your job is to extract the key details and return only valid JSON.

INSTRUCTION:
Convert the bug report into the following JSON schema exactly. Do not include any markdown, explanation, or extra fields.

Schema:
{
  "issue_title": "string",
  "issue_type": "bug | regression | performance | security | other",
  "priority": "low | medium | high | critical",
  "component": "string",
  "environment": "production | staging | development | unknown",
  "steps_to_reproduce": ["string"],
  "expected_behavior": "string",
  "actual_behavior": "string",
  "impact_summary": "string",
  "attachments_required": "boolean"
}

RULES:
- If a field cannot be determined, set its value to null.
- For `steps_to_reproduce`, return a list of concise step statements.
- Use `unknown` for environment when not specified.
- Derive priority from customer impact, affected system, and severity language.

BUG REPORT:
{bug_report_text}
```

---

## Example Input

```
bug_report_text = """
When I submit the order form on production, the page reloads and shows a generic error. The cart total disappears and the order is never created. This started after the most recent release. The affected user is on Chrome 120.
"""
```

## Example Output

```
{
  "issue_title": "Production order form fails with generic error",
  "issue_type": "bug",
  "priority": "high",
  "component": "checkout",
  "environment": "production",
  "steps_to_reproduce": [
    "Open the order form in production",
    "Fill in the cart and submit the form",
    "Observe the page reload and generic error",
    "Notice the cart total disappears and order is not created"
  ],
  "expected_behavior": "The order should complete successfully and show confirmation.",
  "actual_behavior": "The page reloads with a generic error and the cart total disappears, preventing order creation.",
  "impact_summary": "Production checkout is blocked for users on Chrome 120 after the latest release.",
  "attachments_required": false
}
```

---

## Notes & Constraints

**Use this prompt for:**
- Incoming bug reports from customers or QA
- Internal incident ingestion
- Ticket automation and triage pipelines

**Do NOT use this prompt for:**
- Security vulnerability reports requiring specialist handling
- Product feature requests or design feedback
- Legal or compliance issues

**Edge cases:**
- If the report describes multiple unrelated issues, extract the primary issue only.
- If the report contains a screenshot request or log file reference, set `attachments_required` to true.

---

## Changelog

| Version | Date | Change |
|---------|------|--------|
| 1.0 | 2026-05-13 | Initial version |
