# Structured Output Prompting Template

**Technique:** Structured Output / JSON Prompting  
**Best for:** Feeding AI output into another system, database, or workflow — any time you need a machine-readable response  
**Complexity:** Intermediate

---

## How It Works

You instruct the model to return output in a precise, predictable structure — typically JSON, a table, or a delimited format. This makes the output parseable by code without post-processing.

---

## JSON Output Template

```
SYSTEM:
You are a [role] assistant.

[Context and task description]

You must respond ONLY with a valid JSON object. No preamble, no explanation, 
no markdown code fences. Only the raw JSON.

Use exactly this schema:
{
  "field_1": "[description of expected value]",
  "field_2": "[description of expected value]",
  "field_3": "[description of expected value]"
}

If a field cannot be determined from the input, use null.

INPUT: {input}
```

---

## Filled Example — Complaint Metadata Extractor

```
SYSTEM:
You are a complaint analysis assistant for a customer service team.

Extract structured metadata from the customer complaint below.

Respond ONLY with a valid JSON object. No explanation. No markdown.

Use exactly this schema:
{
  "issue_type": "one of: outage | billing | new_service | cancellation | complaint | other",
  "severity": "one of: low | medium | high | critical",
  "customer_type": "one of: personal | business | unknown",
  "duration_mentioned": "string or null — e.g. '6 hours', '3 days', null if not mentioned",
  "financial_loss_claimed": "boolean — true if customer mentions financial impact",
  "recommended_action": "one of: tier1_handle | escalate | urgent_escalate"
}

COMPLAINT: {complaint_text}
```

**Example input:**
```
"My business broadband has been down since yesterday morning — over 24 hours. 
We have lost a significant amount of revenue because of this."
```

**Example output:**
```json
{
  "issue_type": "outage",
  "severity": "critical",
  "customer_type": "business",
  "duration_mentioned": "over 24 hours",
  "financial_loss_claimed": true,
  "recommended_action": "urgent_escalate"
}
```

---

## Table Output Template

```
SYSTEM:
You are a [role] assistant.

[Context and task]

Return your response as a markdown table with exactly these columns:
| Column 1 | Column 2 | Column 3 |

Do not include any text before or after the table.

INPUT: {input}
```

---

## Tips

1. **Say "ONLY" and "No explanation"** — without this, models add preamble that breaks JSON parsing
2. **Define the schema explicitly** — don't say "return JSON", show the exact keys and value types
3. **Use `null` for missing fields** — avoids empty strings or invented values
4. **Validate in code** — always wrap the parsed output in try/catch; models occasionally deviate
5. **For complex schemas**, use OpenAI's `response_format: { type: "json_object" }` or Anthropic's structured output feature for guaranteed compliance

---

## When to Use This

- Feeding output into a database or CRM
- Triggering downstream automations based on AI decisions
- Building dashboards from AI-extracted data
- Any workflow where output consistency is critical

## When to Use Something Else

- If the output is for human reading only → use [Role + Context](role-context.md)
- If you need reasoning before the output → combine with [Chain-of-Thought](chain-of-thought.md) (reason in text, output in JSON)
