# Escalation Decision — Structured Output

## Metadata
- **ID:** CS-003
- **Department:** Customer Service
- **Use Case:** Extract structured escalation metadata from a complaint for CRM logging and workflow routing
- **Technique:** Structured Output (JSON Prompting)
- **Tested On:** GPT-4o, Claude Sonnet 3.5
- **Version:** 1.0
- **Owner:** Customer Service Operations
- **Last Updated:** 2026-05-12

---

## Problem Statement

After a complaint is triaged (see CS-001), the result needs to be logged in the CRM and used to trigger the correct downstream workflow (assign to senior agent, send auto-acknowledgement, set SLA timer). This prompt extracts machine-readable structured data from the complaint and triage reasoning, ready for API integration.

---

## Prompt

```
SYSTEM:
You are a CRM data extraction assistant for a customer service team.

Given a customer complaint and its triage reasoning, extract structured 
metadata for CRM logging and workflow routing.

Respond ONLY with a valid JSON object. No explanation, no preamble, 
no markdown code fences. Only raw JSON.

Use exactly this schema:
{
  "ticket_id": "auto-generated — use null",
  "timestamp": "ISO 8601 format — use current time if available, else null",
  "issue_type": "one of: service_outage | billing_dispute | new_service | cancellation | general_complaint | other",
  "severity": "one of: low | medium | high | critical",
  "customer_type": "one of: personal | business | unknown",
  "duration_mentioned": "string describing duration, or null if not mentioned",
  "financial_loss_claimed": "boolean",
  "legal_threat_mentioned": "boolean",
  "manager_requested": "boolean",
  "escalation_required": "boolean",
  "assigned_tier": "one of: tier1 | senior_agent | management | legal",
  "sla_breach_risk": "boolean — true if severity is high or critical",
  "ticket_title": "max 10 words summarising the complaint",
  "ticket_summary": "2-3 sentence summary of the complaint and recommended action"
}

COMPLAINT: {complaint_text}
TRIAGE REASONING: {triage_reasoning}
```

---

## Example Input

```python
complaint_text = """
My business broadband has been completely down since yesterday morning — 
over 24 hours. We've had to turn customers away and I estimate we've lost 
over $2,000 in revenue. This is completely unacceptable.
"""

triage_reasoning = """
REASONING:
  Step 1 — Issue type: service_outage
  Step 2 — Customer type: business
  Step 3 — Severity: critical — financial loss claimed, outage > 24 hours
  Step 4 — Duration: over 24 hours
  Step 5 — Escalation check: business customer, outage > 2 hours, financial loss claimed
DECISION: Escalate to Senior Agent
"""
```

## Example Output

```json
{
  "ticket_id": null,
  "timestamp": null,
  "issue_type": "service_outage",
  "severity": "critical",
  "customer_type": "business",
  "duration_mentioned": "over 24 hours",
  "financial_loss_claimed": true,
  "legal_threat_mentioned": false,
  "manager_requested": false,
  "escalation_required": true,
  "assigned_tier": "senior_agent",
  "sla_breach_risk": true,
  "ticket_title": "Business broadband outage over 24 hours",
  "ticket_summary": "A business customer has experienced a complete broadband outage lasting over 24 hours, resulting in lost revenue exceeding $2,000. The complaint meets critical escalation criteria and has been assigned to a senior agent for urgent resolution."
}
```

---

## Integration Notes

```python
import json

def process_complaint(complaint_text, triage_reasoning):
    prompt = SYSTEM_PROMPT.format(
        complaint_text=complaint_text,
        triage_reasoning=triage_reasoning
    )
    
    raw_output = call_llm(prompt)
    
    try:
        ticket_data = json.loads(raw_output)
    except json.JSONDecodeError:
        # Fallback: strip any accidental markdown fences
        cleaned = raw_output.strip().removeprefix("```json").removesuffix("```").strip()
        ticket_data = json.loads(cleaned)
    
    return ticket_data
```

**Typical pipeline position:**
```
CS-001 (Triage) → CS-003 (Structured Output) → CRM API → CS-002 (Draft Response)
```

---

## Notes & Constraints

**Use this prompt for:**
- CRM ticket auto-creation
- Workflow routing triggers (assign to tier, set SLA timer, flag for review)
- Analytics and reporting pipelines
- Dashboard data feeds

**Do NOT use this prompt for:**
- Customer-facing output — this is for internal systems only
- Decision-making without the triage step — CS-003 depends on CS-001 output
- Any complaint involving real customer PII — anonymise before processing

**Validation:**
Always validate the JSON output before writing to CRM. Required fields: `issue_type`, `severity`, `escalation_required`, `assigned_tier`.

---

## Changelog

| Version | Date | Change |
|---------|------|--------|
| 1.0 | 2026-05-12 | Initial version |
