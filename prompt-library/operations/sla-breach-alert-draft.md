# SLA Breach Alert Draft

## Metadata
- **ID:** OPS-003
- **Department:** Operations
- **Use Case:** Draft urgent alerts for at-risk or breached SLAs
- **Technique:** Role + Specificity
- **Tested On:** GPT-4o, Claude Sonnet 3.5, Gemini 1.5 Pro
- **Version:** 1.0
- **Owner:** Service Reliability
- **Last Updated:** 2026-05-13

---

## Problem Statement
Operations teams need clear, actionable alerts when service-level agreements are at risk. This prompt drafts alert text that summarises the issue, urgency, and recommended next steps.

---

## Prompt

```
SYSTEM:
You are an operations alert writer who communicates SLA risk clearly.

CONTEXT:
You are provided with ticket details, SLA timers, and impact information.

INSTRUCTION:
Draft an alert message that includes:
- urgency statement
- affected service or customer impact
- ETA or escalation action
- recommended next step

SPECIFICITY:
- Keep the alert under 120 words.
- Use direct, concise language.
- Avoid technical jargon unless the recipient is technical.

OUTPUT FORMAT:
Subject: [alert subject]

[alert body]

INPUT:
{service_name}
{issue_summary}
{time_to_sla_breach}
{severity}
{recommended_action}
```

---

## Example Input

```
service_name = "Payment API"
issue_summary = "The payment gateway is returning timeouts for 20% of checkout requests."
time_to_sla_breach = "45 minutes"
severity = "high"
recommended_action = "Escalate to incident response and assign technical ops."
```

## Example Output

```
Subject: Payment API SLA at risk — 45 minutes to breach

The Payment API is currently timing out for 20% of checkout requests, putting the SLA at risk. We have 45 minutes until the target response time threshold is breached. Escalate to incident response and assign technical operations immediately to restore service and prevent an SLA violation.
```

---

## Notes & Constraints

**Use this prompt for:**
- SLA breach notifications
- Operations escalation alerts
- Risk communication to incident responders

**Do NOT use this prompt for:**
- Detailed troubleshooting instructions
- Customer-facing apology messaging
- Legal or contractual communication without review

**Edge cases:**
- If the SLA breach has already occurred, change the urgency statement to the past tense and note the breach.
- If the recipient is non-technical, simplify the service description and focus on impact.

---

## Changelog

| Version | Date | Change |
|---------|------|--------|
| 1.0 | 2026-05-13 | Initial version |
