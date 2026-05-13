# The CRISP Framework

CRISP is a 5-part model for writing prompts that produce consistent, high-quality outputs. It works across all major LLMs (GPT, Claude, Gemini) and all use cases.

Use it as a checklist before every prompt you write or review.

---

## The Five Elements

### C — Context
**Set the scene.** Give the model the background it needs to understand the situation.

Without context, the model makes assumptions — and those assumptions are often wrong.

> ❌ Without: `"Summarise this complaint."`
>
> ✅ With: `"We are a telecoms customer service team. A business customer has submitted a complaint about a service outage lasting 6 hours during peak trading hours."`

---

### R — Role
**Tell the model who to be.** Assigning a role shapes the model's vocabulary, tone, and reasoning frame.

> ❌ Without: `"Write a response."`
>
> ✅ With: `"You are a senior customer service agent with 10 years of experience handling enterprise accounts."`

---

### I — Instruction
**State the exact task.** Be explicit and specific. Vague instructions produce vague outputs.

> ❌ Without: `"Help with this."`
>
> ✅ With: `"Write a professional, empathetic response that acknowledges the issue, states we are investigating, and commits to a resolution within 2 hours."`

---

### S — Specificity
**Add constraints.** Tell the model what format, length, audience, and structure you expect.

> ❌ Without: *(no constraints — model writes whatever length it wants)*
>
> ✅ With: `"Keep the response under 80 words. Use a single paragraph. No bullet points. Avoid technical jargon."`

---

### P — Persona / Output Format
**Define the tone and how the output should be structured.** This is especially important when the output feeds into another system or is customer-facing.

> ❌ Without: *(model picks its own tone)*
>
> ✅ With: `"Respond in a warm, professional tone appropriate for a formal business communication. Sign off with the agent's name placeholder: [Agent Name]."`

---

## CRISP in Practice — Full Example

**Task:** Draft a response to an unhappy enterprise customer whose internet has been down for 6 hours.

```
CONTEXT:
We are a telecoms company. A business customer has reported that their 
dedicated internet line has been down for 6 hours during a working day, 
causing significant disruption to their operations.

ROLE:
You are a senior customer service agent specialising in enterprise accounts.

INSTRUCTION:
Write a professional, empathetic response to this customer that:
1. Acknowledges the severity of the outage
2. Apologises sincerely without admitting legal liability
3. States that a technical team has been assigned
4. Commits to a resolution update within 2 hours

SPECIFICITY:
Keep the response under 100 words. Use a single paragraph followed 
by a brief closing. No bullet points. Avoid technical jargon.

PERSONA / FORMAT:
Warm, professional, and reassuring. Suitable for a formal email. 
End with: "Yours sincerely, [Agent Name], Enterprise Support Team."
```

---

## CRISP Quick-Reference Card

| Element | Question to Ask | If Missing... |
|---------|----------------|---------------|
| **C**ontext | What does the model need to know about the situation? | Model makes wrong assumptions |
| **R**ole | Who should the model be? | Generic, off-brand output |
| **I**nstruction | What exactly should it do? | Vague, incomplete output |
| **S**pecificity | What constraints apply? | Wrong format, wrong length |
| **P**ersona | What tone and structure? | Inconsistent voice and format |

---

## Tips

- Not every prompt needs all five elements at full length — but you should consciously decide which to include and which to omit
- For system prompts (used in production), always include all five
- For quick one-off tasks, C + I + S is usually sufficient
- Revisit your CRISP breakdown whenever a prompt underperforms — the missing element is usually the cause

---

## Related

- [Prompt Anatomy](prompt-anatomy.md)
- [Writing Guidelines](../guidelines/writing-guidelines.md)
- [Templates](../templates/)
