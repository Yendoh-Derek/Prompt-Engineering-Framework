# Worked Example — TelcoX Customer Service

This example shows how the three Customer Service prompts (CS-001, CS-002, CS-003) work together as a pipeline for a fictional telecoms company, **TelcoX**.

---

## Organisation Context

**TelcoX** is a mid-sized telecommunications provider serving both personal and enterprise customers. Their customer service team handles 500+ inbound complaints per day across email, web forms, and chat.

**Problem being solved:**
- Escalation decisions are inconsistent across agents
- Email response drafting takes 8–12 minutes per complaint
- CRM ticket data entry is manual and error-prone

**Solution:** A three-step AI-assisted workflow using the CS prompt chain.

---

## The Pipeline

```
Inbound complaint
       │
       ▼
[CS-001] Complaint Triage (CoT)
       │  → Structured reasoning + DECISION
       ▼
[CS-003] Structured Output (JSON)
       │  → CRM-ready ticket metadata
       ▼
[CS-002] Email Response Draft
       │  → Human-reviewed draft
       ▼
Agent reviews + sends
       │
       ▼
CRM ticket created and logged
```

---

## Step-by-Step Walkthrough

### Input — Incoming Complaint

```
From: business.owner@example.com
Subject: Broadband completely down — urgent

Our dedicated business broadband has been completely down since 6am this 
morning. It is now 2pm — that's 8 hours. We have 12 staff unable to work 
and have already lost two client meetings. I need someone to call me 
immediately. This is unacceptable.
```

---

### Step 1 — CS-001: Complaint Triage

**Prompt used:** [`../../prompt-library/customer-service/complaint-triage.md`](../../prompt-library/customer-service/complaint-triage.md)

**Output:**

```
REASONING:
  Step 1 — Issue type: service_outage
  Step 2 — Customer type: business — mentions "12 staff", "client meetings", "dedicated business broadband"
  Step 3 — Severity: critical — 8-hour outage, staff unable to work, financial loss implied
  Step 4 — Duration: 8 hours
  Step 5 — Escalation check: business customer ✓, outage > 2 hours ✓, financial loss claimed ✓
DECISION: Escalate to Senior Agent
```

---

### Step 2 — CS-003: Structured Output for CRM

**Prompt used:** [`../../prompt-library/customer-service/escalation-decision.md`](../../prompt-library/customer-service/escalation-decision.md)

**Output:**

```json
{
  "ticket_id": null,
  "timestamp": "2026-05-12T14:03:00Z",
  "issue_type": "service_outage",
  "severity": "critical",
  "customer_type": "business",
  "duration_mentioned": "8 hours",
  "financial_loss_claimed": true,
  "legal_threat_mentioned": false,
  "manager_requested": true,
  "escalation_required": true,
  "assigned_tier": "senior_agent",
  "sla_breach_risk": true,
  "ticket_title": "Business broadband down 8 hours, staff impacted",
  "ticket_summary": "A business customer has experienced a complete broadband outage lasting 8 hours during working hours, impacting 12 staff members and causing missed client meetings. Financial loss is implied. The customer has explicitly requested a callback. Escalated to senior agent as urgent priority."
}
```

---

### Step 3 — CS-002: Draft Email Response

**Prompt used:** [`../../prompt-library/customer-service/email-response-drafting.md`](../../prompt-library/customer-service/email-response-drafting.md)

**Output (draft — for agent review before sending):**

```
Subject: Urgent: Your Business Broadband — Senior Team Assigned

Dear Valued Customer,

I sincerely apologise for the serious disruption your business has 
experienced today. An 8-hour outage affecting your entire team is 
completely unacceptable, and this has been escalated to our senior 
technical team as our highest priority. A senior member of our team 
will call you within the next 30 minutes to give you a direct update 
and confirm a resolution timeline.

We understand the impact this is having on your business and we are 
committed to getting you back online as quickly as possible.

Kind regards,
[Agent Name]
Senior Customer Support Team
```

**Agent review notes:**
- ✅ Tone is correct — empathetic and urgent
- ✅ No legal liability admitted
- ⚠️ Agent should add: customer's name (if found in account), actual ticket reference number
- ⚠️ Agent should confirm: is 30-minute callback realistic given current queue?

---

## Results at TelcoX (Hypothetical)

| Metric | Before | After |
|--------|--------|-------|
| Average triage decision time | 4 min | 45 sec |
| Email draft time | 10 min | 2 min (review only) |
| CRM entry time | 5 min | Automated |
| Escalation consistency score | ~70% | ~96% |

---

## Files in This Example

- `README.md` — this file
- `sample-complaint.txt` — the raw input complaint
- `step1-triage-output.txt` — CS-001 output
- `step2-crm-json.json` — CS-003 output
- `step3-email-draft.txt` — CS-002 output
- `pipeline.py` — Python pseudocode for the full chain

---

## Related

- [Customer Service Prompt Library](../../prompt-library/customer-service/)
- [Prompt Chain Template](../../templates/prompt-chain.md)
- [Agentic Workflow Template](../../templates/agentic-workflow.md)
