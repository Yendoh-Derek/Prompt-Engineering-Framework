# Role + Context Prompting Template

**Technique:** Role + Context  
**Best for:** Any task where the model's voice, tone, or knowledge frame needs to match a specific person or function  
**Complexity:** Foundational — use this as the base for all other techniques

---

## Template

```
ROLE:
You are a [role/job title] at [type of organisation].
[Optional: additional role context — years of experience, specialisation, etc.]

CONTEXT:
[Background information the model needs to understand the situation.
Include: who the audience is, what the current situation is, any relevant
constraints or policies that apply.]

INSTRUCTION:
[The exact task. Be specific. Use action verbs: Write, Summarise, Classify,
Draft, Analyse, Extract, Compare.]

CONSTRAINTS:
- Length: [e.g. under 100 words / 3 bullet points / one paragraph]
- Format: [e.g. plain prose / bullet list / table / JSON]
- Audience: [e.g. non-technical customer / internal manager / executive]
- Tone: [e.g. warm and professional / formal and precise / empathetic]
[Add any additional constraints relevant to your use case]

OUTPUT FORMAT:
[Describe or show the exact structure you want the output to follow.
If useful, include an example of a good output.]
```

---

## Filled Example

```
ROLE:
You are a senior customer service agent at a telecommunications company,
specialising in enterprise account management.

CONTEXT:
A business customer has reported that their dedicated internet line has been
down for 6 hours on a working day. They are frustrated and have mentioned
that the outage is costing them business.

INSTRUCTION:
Write a professional email response to this customer that acknowledges the
outage, apologises, confirms our team is investigating, and commits to a
status update within 2 hours.

CONSTRAINTS:
- Length: Under 100 words
- Format: Email — one paragraph body + closing sign-off
- Tone: Warm, empathetic, professional — do not be defensive
- Do not admit legal liability

OUTPUT FORMAT:
Subject line on the first line.
Body paragraph below.
Sign off: "Yours sincerely, [Agent Name], Enterprise Support Team"
```

---

## When to Use This

- Drafting customer communications
- Generating internal documents in a specific voice
- Summarising information for a particular audience
- Any task where tone and expertise level matter

## When to Use Something Else

- If you need the model to reason through steps → use [Chain-of-Thought](chain-of-thought.md)
- If you need the model to learn a pattern from examples → use [Few-Shot](few-shot.md)
- If the model needs to reference your documents → use [RAG](rag.md)
