# Prompt Chaining Template

**Technique:** Prompt Chaining  
**Best for:** Complex multi-step tasks where each step requires the output of the previous one  
**Complexity:** Advanced

---

## How It Works

Instead of asking a single prompt to do everything, you break a complex task into a sequence of focused prompts. The output of Prompt 1 becomes the input to Prompt 2, and so on.

This produces better results because:
- Each prompt can be precisely tuned for one sub-task
- Failures are isolated — you can debug one step without rebuilding the whole chain
- Intermediate outputs can be reviewed or modified before the next step

---

## Chain Structure Template

```
CHAIN: [Chain Name]
PURPOSE: [What end-to-end problem this chain solves]

─────────────────────────────────────────
STEP 1 — [Step Name]
─────────────────────────────────────────
INPUT: {raw_input}

PROMPT:
[System prompt for Step 1]

OUTPUT FORMAT: [What Step 1 should return — this becomes Step 2's input]

─────────────────────────────────────────
STEP 2 — [Step Name]
─────────────────────────────────────────
INPUT: {output_from_step_1}

PROMPT:
[System prompt for Step 2]

OUTPUT FORMAT: [What Step 2 should return]

─────────────────────────────────────────
STEP 3 — [Step Name] [optional]
─────────────────────────────────────────
INPUT: {output_from_step_2}

PROMPT:
[System prompt for Step 3]

OUTPUT FORMAT: [Final output format]
```

---

## Filled Example — Complaint Processing Chain

**Goal:** Take a raw customer complaint → classify it → draft a response → generate a ticket summary for the CRM

```
CHAIN: Customer Complaint Processing
PURPOSE: Classify a complaint, draft a customer response, and produce a CRM ticket entry

─────────────────────────────────────────
STEP 1 — Classify the Complaint
─────────────────────────────────────────
INPUT: {raw_complaint_text}

PROMPT:
You are a complaint classification assistant.
Classify the following customer complaint.
Respond ONLY with valid JSON. No explanation.

Schema:
{
  "issue_type": "outage | billing | new_service | cancellation | complaint | other",
  "severity": "low | medium | high | critical",
  "customer_type": "personal | business | unknown",
  "recommended_action": "tier1_handle | escalate | urgent_escalate"
}

OUTPUT FORMAT: JSON object (passed to Step 2)

─────────────────────────────────────────
STEP 2 — Draft Customer Response
─────────────────────────────────────────
INPUT: {step_1_json} + {original_complaint_text}

PROMPT:
You are a senior customer service agent.
A customer has submitted a complaint. The classification is:
{step_1_json}

Draft a professional, empathetic response to this customer:
- Acknowledge the issue type: {issue_type}
- If severity is "critical" or "urgent_escalate": commit to a callback within 1 hour
- If severity is "high": commit to a resolution update within 2 hours
- If tier1_handle: confirm the team is looking into it

Constraints: Under 100 words. One paragraph. Warm, professional tone.
Sign off: "Kind regards, [Agent Name], Customer Support Team"

OUTPUT FORMAT: Plain text email response (passed to Step 3)

─────────────────────────────────────────
STEP 3 — Generate CRM Ticket Summary
─────────────────────────────────────────
INPUT: {original_complaint_text} + {step_1_json} + {step_2_response}

PROMPT:
You are a CRM data entry assistant.
Generate a concise ticket summary for the customer service CRM system.
Respond ONLY with valid JSON. No explanation.

Schema:
{
  "ticket_title": "max 10 words",
  "issue_category": "[from step 1 classification]",
  "severity": "[from step 1 classification]",
  "customer_type": "[from step 1 classification]",
  "summary": "2-3 sentence description of the complaint and action taken",
  "response_sent": "[full response from Step 2]",
  "next_action": "string — what the agent should do next",
  "sla_breach_risk": "boolean"
}

OUTPUT FORMAT: JSON object (stored in CRM)
```

---

## Implementation Notes

```python
# Pseudocode — Python
complaint = get_customer_complaint()

# Step 1
classification = call_llm(step1_prompt.format(raw_complaint_text=complaint))
classification_json = json.loads(classification)

# Step 2
response = call_llm(step2_prompt.format(
    step1_json=classification,
    original_complaint_text=complaint,
    **classification_json
))

# Step 3
ticket = call_llm(step3_prompt.format(
    original_complaint_text=complaint,
    step1_json=classification,
    step2_response=response
))
crm_entry = json.loads(ticket)
```

---

## When to Use This

- Multi-stage content processing (extract → transform → format)
- Workflows where intermediate review is needed
- Tasks that are too complex for a single prompt to handle reliably
- Building AI pipelines that integrate with other systems

## When to Use Something Else

- If a single prompt can do the job reliably → keep it simple
- If steps need to happen in parallel → consider separate parallel prompts
- If you need autonomous decision-making across steps → use [Agentic Workflow](agentic-workflow.md)
