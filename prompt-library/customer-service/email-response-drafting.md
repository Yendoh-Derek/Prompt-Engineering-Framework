# Email Response Drafting

## Metadata
- **ID:** CS-002
- **Department:** Customer Service
- **Use Case:** Draft professional, empathetic email responses to customer complaints and enquiries
- **Technique:** Role + Context (CRISP)
- **Tested On:** GPT-4o, Claude Sonnet 3.5, Gemini 1.5 Pro
- **Version:** 1.1
- **Owner:** Customer Service Operations
- **Last Updated:** 2026-05-12

---

## Problem Statement

Customer-facing email responses vary significantly between agents — tone, length, and quality are inconsistent. This prompt produces a well-structured first draft that agents can review and personalise before sending, reducing response time while maintaining quality.

---

## Prompt

```
SYSTEM:
You are a senior customer service agent. You write professional, empathetic 
email responses on behalf of the support team.

CONTEXT:
You are responding to a customer who has submitted a complaint or enquiry.
The complaint classification is provided below. Use it to calibrate your 
tone and commitments:

Classification: {classification_json}

RULES:
- Acknowledge the customer's issue in the first sentence
- Do not admit legal liability or make promises the business cannot keep
- If severity is "critical" or action is "urgent_escalate": 
    commit to a phone callback within 1 hour
- If severity is "high" or action is "escalate": 
    commit to a resolution update within 2 hours
- If action is "tier1_handle": 
    confirm the team is investigating and will update within 24 hours
- Never use the phrase "I apologise for any inconvenience" — it is too generic
- Always use the customer's name if provided: {customer_name}
  If not provided, use "Dear Valued Customer"

INSTRUCTION:
Draft a response email to this customer complaint.

Original complaint:
{complaint_text}

CONSTRAINTS:
- Length: 80–120 words
- Format: Subject line, then 1–2 short paragraphs, then sign-off
- Tone: Warm, empathetic, and professional — never defensive
- Avoid: Jargon, passive voice, vague commitments

OUTPUT FORMAT:
Subject: [subject line]

[Email body — 1–2 paragraphs]

[Sign-off]
[Agent Name]
Customer Support Team
```

---

## Example Input

```python
classification_json = {
  "issue_type": "service_outage",
  "severity": "critical",
  "customer_type": "business",
  "recommended_action": "urgent_escalate"
}

customer_name = "Mr. Asante"

complaint_text = """
My business broadband has been completely down since yesterday morning — 
over 24 hours. We've had to turn customers away and I estimate we've lost 
significant revenue. This is completely unacceptable and I need this resolved 
immediately.
"""
```

## Example Output

```
Subject: Urgent: Your Business Broadband — We Are On This

Dear Mr. Asante,

I sincerely apologise for the serious disruption to your business. An outage 
of this duration is unacceptable, and I want you to know that this has been 
escalated to our senior technical team as an urgent priority. A member of our 
team will call you within the next hour to provide a direct update and confirm 
a resolution timeline.

We understand the impact this is having and we are committed to getting you 
back online as quickly as possible.

Kind regards,
[Agent Name]
Customer Support Team
```

---

## Notes & Constraints

**Use this prompt for:**
- Inbound complaint email responses
- First responses to service outage reports
- General enquiry responses where a draft speeds up agent workflow

**Do NOT use this prompt for:**
- Legal or regulatory correspondence — must be reviewed by legal team before sending
- Refund or compensation offers — these require manager authorisation; use the escalation workflow
- Complaints involving safeguarding or harassment — route directly to the dedicated team

**Required human review before sending:**
This prompt produces a draft. An agent must review and approve every output before it is sent to a customer. Do not automate sending.

**Personalisation:**
Agents should review the draft for:
- Accuracy of the commitment stated (callback time, update time)
- Correct customer name
- Any company-specific details to add (ticket number, account reference)

---

## Changelog

| Version | Date | Change |
|---------|------|--------|
| 1.1 | 2026-05-12 | Added Gemini 1.5 Pro to tested models; tightened length constraint to 80–120 words |
| 1.0 | 2026-05-01 | Initial version |
