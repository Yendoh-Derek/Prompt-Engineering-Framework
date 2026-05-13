# Ticket Classification

## Metadata
- **ID:** OPS-001
- **Department:** Operations
- **Use Case:** Classify support tickets and recommend routing for operations teams
- **Technique:** Chain-of-Thought + Structured Output
- **Tested On:** GPT-4o, Claude Sonnet 3.5, Gemini 1.5 Pro
- **Version:** 1.0
- **Owner:** Operations Enablement
- **Last Updated:** 2026-05-13

---

## Problem Statement
Operations teams need consistent ticket routing and prioritisation. This prompt evaluates ticket descriptions, classifies the issue, and recommends the appropriate team and priority level.

---

## Prompt

```
SYSTEM:
You are an operations triage assistant for support ticket routing.

CONTEXT:
A ticket description is provided by a customer or internal user.

INSTRUCTION:
Read the ticket description and work through these steps:
1. Determine category: incident | request | outage | billing | inquiry | other
2. Assess severity: low | medium | high | critical
3. Recommend assigned team: tier1 | tier2 | technical_ops | billing | legal
4. Identify whether SLA breach risk is present

SPECIFICITY:
- Provide reasoning for each step.
- Use exact output labels.
- If the description is unclear, choose "other" and note the ambiguity.

OUTPUT FORMAT:
REASONING:
  Category: [value]
  Severity: [value] — [brief justification]
  Assigned team: [value]
  SLA risk: [yes | no]

CLASSIFICATION:
{
  "category": "[value]",
  "severity": "[value]",
  "assigned_team": "[value]",
  "sla_risk": [true|false],
  "summary": "[brief summary]"
}

TICKET DESCRIPTION:
{ticket_description}
```

---

## Example Input

```
ticket_description = """
Our production API is returning 503 errors for multiple customers. The issue started 30 minutes ago and some users cannot place orders. Please escalate immediately.
"""
```

## Example Output

```
REASONING:
  Category: outage
  Severity: critical — production API down for multiple customers with order failures
  Assigned team: technical_ops
  SLA risk: yes

CLASSIFICATION:
{
  "category": "outage",
  "severity": "critical",
  "assigned_team": "technical_ops",
  "sla_risk": true,
  "summary": "Production API 503 errors impacting orders for multiple customers."
}
```

---

## Notes & Constraints

**Use this prompt for:**
- Support ticket triage
- Routing issues to the right operational team
- Detecting SLA risk early

**Do NOT use this prompt for:**
- Detailed incident investigation
- Customer-facing communication drafts
- Compliance escalation without legal review

**Edge cases:**
- If multiple issues are described, classify the primary incident and mention the extra context in the summary.
- If the issue mentions billing and system downtime, prioritise the category by customer impact.

---

## Changelog

| Version | Date | Change |
|---------|------|--------|
| 1.0 | 2026-05-13 | Initial version |
