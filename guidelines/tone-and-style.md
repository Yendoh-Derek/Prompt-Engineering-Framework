# Tone and Style Guidelines

Prompts must specify the tone and style of the output. Leaving tone unspecified produces inconsistent results — the model will default to its own judgement, which may not match your brand or context.

---

## Tone Reference Table

Use this table to select the right tone descriptor for your use case:

| Context | Recommended Tone | Avoid |
|---------|-----------------|-------|
| Customer-facing (standard) | Warm, professional, clear | Overly formal, jargon-heavy |
| Customer-facing (complaint resolution) | Empathetic, reassuring, direct | Defensive, legalistic, dismissive |
| Internal team communication | Clear, concise, collegial | Over-formal, bureaucratic |
| Executive summary / board report | Formal, precise, objective | Casual, hedging language |
| HR communications | Neutral, respectful, policy-appropriate | Casual, emotional, judgmental |
| Technical documentation | Precise, structured, example-rich | Vague, narrative-heavy |
| Marketing / campaign copy | Engaging, brand-aligned, action-oriented | Dry, passive, generic |

---

## How to Specify Tone in a Prompt

Always include a tone instruction in the **Persona (P)** element of your CRISP prompt.

**Examples:**

```
Write in a warm, professional tone appropriate for a business email 
to an enterprise customer. Avoid jargon and keep language plain.
```

```
Use a formal, objective tone suitable for a board-level summary. 
Avoid hedging language. Be direct and evidence-based.
```

```
Write in an empathetic, supportive tone. Acknowledge the customer's 
frustration before offering a solution. Do not be defensive.
```

---

## Consistency Standards

When multiple team members are writing prompts for the same function (e.g. customer service), align on:

1. **Salutation style** — "Hi [Name]" vs "Dear [Name]" vs no salutation
2. **Sign-off style** — "Kind regards" vs "Best regards" vs "Yours sincerely"
3. **First-person voice** — "We" (company) vs "I" (agent) vs third-person
4. **Brand terms** — decide on standard product names, service names, and team titles and include them in the system prompt

---

## Audience-Specific Language

Always specify the audience. The model will adjust vocabulary and complexity accordingly.

| Audience | Instruction to include |
|----------|----------------------|
| Non-technical customer | "Use plain language. Avoid technical terms. If technical terms are necessary, define them." |
| Internal technical team | "You can use technical terminology appropriate for an experienced engineering team." |
| Executive leadership | "Be concise and outcome-focused. Lead with findings, not methodology." |
| Legal or compliance | "Use precise, unambiguous language. Avoid colloquialisms. Flag any uncertainty explicitly." |

---

## What to Avoid

| ❌ Avoid | Why |
|---------|-----|
| "Sound natural" | Too vague — model will interpret this differently each time |
| "Be friendly" | Needs a qualifier — friendly means different things in different contexts |
| No tone instruction at all | Model defaults to generic, often robotic output |
| Conflicting tone instructions | e.g. "Be formal and casual" — model will pick one inconsistently |
