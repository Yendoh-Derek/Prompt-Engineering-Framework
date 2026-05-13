# Quick Start — 5 Minutes to Your First Prompt

This guide gets a new team member from zero to writing their first well-structured prompt in 5 minutes.

---

## Step 1 — Understand the CRISP Framework (2 min)

Every prompt in this library uses 5 elements. Memorise the acronym:

| Letter | Element | One-line definition |
|--------|---------|---------------------|
| **C** | Context | What's the situation? |
| **R** | Role | Who should the AI be? |
| **I** | Instruction | What exactly should it do? |
| **S** | Specificity | What constraints apply? |
| **P** | Persona | What tone and format? |

→ Full guide: [`framework/crisp-framework.md`](../framework/crisp-framework.md)

---

## Step 2 — Try It Right Now (2 min)

Take a task you do every day that involves writing. Apply CRISP:

**Before (no structure):**
```
Summarise this email for me.
```

**After (CRISP applied):**
```
C: I work in a customer service team at a telecoms company.
R: You are an expert at summarising customer communications concisely.
I: Summarise the key issue and requested action from this customer email.
S: Max 2 sentences. Plain language. No jargon.
P: Neutral, factual tone.

EMAIL: [paste email here]
```

Paste both versions into your AI tool and compare the outputs.

---

## Step 3 — Find a Prompt for Your Use Case (1 min)

Before writing from scratch, check if a prompt already exists:

1. Go to [`/prompt-library`](../prompt-library/)
2. Navigate to your department folder
3. If a prompt exists — use it as-is or adapt it
4. If not — write one using the templates below

---

## Common Tasks → Templates

| I want to... | Use this template |
|-------------|-------------------|
| Draft a customer email | [`templates/role-context.md`](../templates/role-context.md) |
| Classify incoming messages | [`templates/few-shot.md`](../templates/few-shot.md) |
| Make a triage/routing decision | [`templates/chain-of-thought.md`](../templates/chain-of-thought.md) |
| Answer questions from our documents | [`templates/rag.md`](../templates/rag.md) |
| Extract data for a system/database | [`templates/structured-output.md`](../templates/structured-output.md) |
| Chain multiple AI steps together | [`templates/prompt-chain.md`](../templates/prompt-chain.md) |

---

## Before You Share a Prompt With the Team

1. Run it through the [Testing Checklist](../evaluation/testing-checklist.md)
2. Make sure it has no PII or sensitive data — see [What Not to Include](../guidelines/what-not-to-include.md)
3. Document it using the schema in [CONTRIBUTING.md](../CONTRIBUTING.md)
4. Submit a Pull Request

---

## The One Rule to Remember

> AI output is a first draft, not a final answer.
>
> Always review before you send, submit, or act on it.

---

## Need Help?

- Browse the [Glossary](glossary.md) for unfamiliar terms
- Check the [FAQ](faq.md) for common questions
- Open a GitHub Issue with the label `question`
