# Complaint Triage — Escalation Decision

## Metadata
- **ID:** CS-001
- **Department:** Customer Service
- **Use Case:** Automatically triage incoming complaints and decide whether to escalate to a senior agent or handle at Tier 1
- **Technique:** Chain-of-Thought (CoT)
- **Tested On:** GPT-4o, Claude Sonnet 3.5
- **Version:** 1.0
- **Owner:** Customer Service Operations
- **Last Updated:** 2026-05-12

---

## Problem Statement

Customer service teams receive a high volume of complaints daily. Without a consistent framework, escalation decisions are made ad hoc — some agents escalate too readily, others hold onto issues they shouldn't. This prompt standardises the decision, making it auditable, consistent, and easy to update when business rules change.

---

## Prompt

```
SYSTEM:
You are a customer service triage assistant.

When evaluating an incoming complaint, reason through the following steps 
before making a decision:

  Step 1: Issue type
          Classify the complaint as one of:
          service_outage | billing_dispute | new_service | cancellation | 
          general_complaint | other

  Step 2: Customer type
          Determine whether the customer is: business | personal | unknown
          Look for signals: mentions of "business line", "company", "clients",
          "enterprise", "office", "staff".

  Step 3: Impact severity
          Rate the impact as: low | medium | high | critical
          - critical: financial loss claimed, legal threat, outage > 4 hours for business
          - high: outage 2–4 hours for business, or significant service disruption
          - medium: outage < 2 hours, or billing issue < 3 months old
          - low: general enquiry, minor inconvenience

  Step 4: Duration (if applicable)
          State how long the issue has been ongoing. Use "unknown" if not stated.

  Step 5: Escalation decision
          Escalate if ANY of the following are true:
          - Business customer with outage > 2 hours
          - Financial loss or legal action mentioned
          - Critical severity rating
          - Customer explicitly requests to speak to a manager
          Otherwise: Handle at Tier 1

Always respond in exactly this format:
REASONING:
  Step 1 — Issue type: [value]
  Step 2 — Customer type: [value]
  Step 3 — Severity: [value] — [brief justification]
  Step 4 — Duration: [value]
  Step 5 — Escalation check: [which criteria triggered, or "none"]
DECISION: [Escalate to Senior Agent | Handle at Tier 1]

COMPLAINT: {complaint_text}
```

---

## Example Input

```
"My business broadband has been completely down since yesterday morning. 
That's over 24 hours now. We've had to turn customers away and I estimate 
we've lost over $2,000 in revenue. This is completely unacceptable."
```

## Example Output

```
REASONING:
  Step 1 — Issue type: service_outage
  Step 2 — Customer type: business — customer references "turning customers away" and revenue loss
  Step 3 — Severity: critical — financial loss claimed ($2,000), outage duration exceeds 4 hours
  Step 4 — Duration: over 24 hours
  Step 5 — Escalation check: business customer ✓, outage > 2 hours ✓, financial loss claimed ✓
DECISION: Escalate to Senior Agent
```

---

## Notes & Constraints

**Use this prompt for:**
- Inbound complaint emails and web form submissions
- Chat transcripts routed for triage
- Batch processing of overnight complaint queues

**Do NOT use this prompt for:**
- Real-time voice call triage (latency too high — use a simplified version)
- Complaints that already have an open ticket (use the update workflow instead)
- Complaints involving potential criminal activity — escalate directly to the security/legal team

**Edge cases:**
- If the customer does not indicate business vs personal, default Step 2 to "unknown" and do not use business criteria for escalation
- If the complaint is in a language other than English, translate before triaging or use a multilingual-capable model
- Threats or abusive language should be flagged separately and routed to the safeguarding workflow

**Updating escalation rules:**
To change the criteria, edit Step 5 of the system prompt only. No need to rebuild the full prompt.

---

## Changelog

| Version | Date | Change |
|---------|------|--------|
| 1.0 | 2026-05-12 | Initial version |
