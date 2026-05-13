"""
TelcoX Customer Service Pipeline
=================================
End-to-end example connecting CS-001 (Triage), CS-003 (Structured Output),
and CS-002 (Email Draft) using the Anthropic Claude API.

This is a reference implementation — adapt to your stack and CRM.
"""

import json
import anthropic

client = anthropic.Anthropic()  # uses ANTHROPIC_API_KEY env variable
MODEL = "claude-sonnet-4-20250514"


# ─────────────────────────────────────────
# PROMPTS (imported from prompt library)
# ─────────────────────────────────────────

TRIAGE_PROMPT = """
You are a customer service triage assistant.

When evaluating an incoming complaint, reason through the following steps 
before making a decision:

  Step 1: Issue type
          Classify as: service_outage | billing_dispute | new_service | 
          cancellation | general_complaint | other

  Step 2: Customer type
          Determine: business | personal | unknown

  Step 3: Impact severity
          Rate: low | medium | high | critical

  Step 4: Duration
          State how long the issue has been ongoing, or "unknown".

  Step 5: Escalation decision
          Escalate if ANY are true:
          - Business customer with outage > 2 hours
          - Financial loss or legal action mentioned
          - Critical severity
          - Manager explicitly requested
          Otherwise: Handle at Tier 1

Always respond in exactly this format:
REASONING:
  Step 1 — Issue type: [value]
  Step 2 — Customer type: [value]
  Step 3 — Severity: [value] — [brief justification]
  Step 4 — Duration: [value]
  Step 5 — Escalation check: [criteria triggered or "none"]
DECISION: [Escalate to Senior Agent | Handle at Tier 1]

COMPLAINT: {complaint_text}
"""

STRUCTURED_OUTPUT_PROMPT = """
You are a CRM data extraction assistant.

Given a customer complaint and its triage reasoning, extract structured 
metadata for CRM logging.

Respond ONLY with valid JSON. No explanation, no preamble, no markdown.

Schema:
{{
  "ticket_id": null,
  "issue_type": "service_outage | billing_dispute | new_service | cancellation | general_complaint | other",
  "severity": "low | medium | high | critical",
  "customer_type": "personal | business | unknown",
  "duration_mentioned": "string or null",
  "financial_loss_claimed": "boolean",
  "legal_threat_mentioned": "boolean",
  "manager_requested": "boolean",
  "escalation_required": "boolean",
  "assigned_tier": "tier1 | senior_agent | management | legal",
  "sla_breach_risk": "boolean",
  "ticket_title": "max 10 words",
  "ticket_summary": "2-3 sentence summary"
}}

COMPLAINT: {complaint_text}
TRIAGE REASONING: {triage_reasoning}
"""

EMAIL_DRAFT_PROMPT = """
You are a senior customer service agent. You write professional, empathetic 
email responses on behalf of the support team.

Classification: {classification_json}

RULES:
- Acknowledge the issue in the first sentence
- Do not admit legal liability
- If severity is critical: commit to a callback within 30 minutes
- If severity is high: commit to a resolution update within 2 hours
- If tier1_handle: confirm investigation and update within 24 hours
- Never use "I apologise for any inconvenience"
- Address customer as: {customer_name}

INSTRUCTION:
Draft a response email to this complaint.

Original complaint: {complaint_text}

CONSTRAINTS:
- Length: 80-120 words
- Format: Subject line, then 1-2 short paragraphs, then sign-off
- Tone: Warm, empathetic, professional

OUTPUT FORMAT:
Subject: [subject line]

[Email body]

Kind regards,
[Agent Name]
Customer Support Team
"""


# ─────────────────────────────────────────
# PIPELINE FUNCTIONS
# ─────────────────────────────────────────

def step1_triage(complaint_text: str) -> str:
    """CS-001: Triage the complaint using Chain-of-Thought."""
    response = client.messages.create(
        model=MODEL,
        max_tokens=1024,
        messages=[{
            "role": "user",
            "content": TRIAGE_PROMPT.format(complaint_text=complaint_text)
        }]
    )
    return response.content[0].text


def step2_structured_output(complaint_text: str, triage_reasoning: str) -> dict:
    """CS-003: Extract structured CRM metadata as JSON."""
    response = client.messages.create(
        model=MODEL,
        max_tokens=1024,
        messages=[{
            "role": "user",
            "content": STRUCTURED_OUTPUT_PROMPT.format(
                complaint_text=complaint_text,
                triage_reasoning=triage_reasoning
            )
        }]
    )
    raw = response.content[0].text.strip()

    # Defensive parsing — strip any accidental markdown fences
    if raw.startswith("```"):
        raw = raw.split("```")[1]
        if raw.startswith("json"):
            raw = raw[4:]
    
    return json.loads(raw.strip())


def step3_email_draft(
    complaint_text: str,
    classification: dict,
    customer_name: str = "Valued Customer"
) -> str:
    """CS-002: Draft a customer-facing email response."""
    response = client.messages.create(
        model=MODEL,
        max_tokens=1024,
        messages=[{
            "role": "user",
            "content": EMAIL_DRAFT_PROMPT.format(
                complaint_text=complaint_text,
                classification_json=json.dumps(classification, indent=2),
                customer_name=f"Dear {customer_name}"
            )
        }]
    )
    return response.content[0].text


# ─────────────────────────────────────────
# FULL PIPELINE
# ─────────────────────────────────────────

def process_complaint(complaint_text: str, customer_name: str = "Valued Customer") -> dict:
    """
    Run the full TelcoX complaint processing pipeline.
    
    Returns a dict with:
    - triage_reasoning: str
    - crm_ticket: dict
    - email_draft: str
    """
    print("Step 1: Triaging complaint...")
    triage = step1_triage(complaint_text)
    print(triage)
    print()

    print("Step 2: Extracting CRM metadata...")
    crm_ticket = step2_structured_output(complaint_text, triage)
    print(json.dumps(crm_ticket, indent=2))
    print()

    print("Step 3: Drafting email response...")
    email_draft = step3_email_draft(complaint_text, crm_ticket, customer_name)
    print(email_draft)
    print()

    print("--- HUMAN REVIEW REQUIRED BEFORE SENDING ---")

    return {
        "triage_reasoning": triage,
        "crm_ticket": crm_ticket,
        "email_draft": email_draft
    }


# ─────────────────────────────────────────
# EXAMPLE RUN
# ─────────────────────────────────────────

if __name__ == "__main__":
    sample_complaint = """
    Our dedicated business broadband has been completely down since 6am this 
    morning. It is now 2pm — that's 8 hours. We have 12 staff unable to work 
    and have already lost two client meetings. I need someone to call me 
    immediately. This is unacceptable.
    """

    result = process_complaint(
        complaint_text=sample_complaint,
        customer_name="Valued Customer"  # replace with actual name from CRM lookup
    )
