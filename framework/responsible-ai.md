# Responsible AI Use

AI tools are powerful. They can accelerate work, reduce errors, and unlock new capabilities. They can also produce harmful outputs, expose sensitive data, and create legal and reputational risk if used carelessly.

This guide sets out the principles and practices for responsible AI use across your organisation.

---

## The Core Principle

> **AI outputs are first drafts, not final decisions.**

A human must review, verify, and take responsibility for any AI-generated content before it is used in a high-stakes context — customer communications, financial reports, HR decisions, legal documents.

---

## Hallucinations

### What they are
Hallucinations occur when an LLM generates plausible-sounding but factually incorrect information. The model does not know it is wrong — it has no concept of "truth", only of statistical likelihood.

### Why they happen
- The model was trained on data up to a cutoff date — it cannot know about recent events
- The model fills gaps in its knowledge with the most statistically likely continuation
- Vague or underspecified prompts leave more room for the model to "guess"

### How to reduce them
1. **Use RAG** — ground the model in your actual documents instead of relying on its training data
2. **Use specific, constrained prompts** — less ambiguity means fewer assumptions
3. **Add explicit instructions** — `"If you don't know, say so. Do not guess."`
4. **Always verify figures, dates, names, and citations** from an authoritative source

---

## Data Privacy

### What must never enter a public AI tool

| Category | Examples |
|----------|----------|
| Customer PII | Full names, ID numbers, phone numbers, addresses, account numbers |
| Financial data | Balances, transaction history, billing disputes with identifying info |
| Employee data | Salaries, performance records, disciplinary history, health information |
| Legal matters | Case details, settlement terms, litigation strategy |
| Credentials | API keys, passwords, access tokens, internal system URLs |
| Confidential strategy | Unpublished pricing, M&A activity, competitive intelligence |

### Why this matters
When you submit data to a public AI tool (e.g. ChatGPT free tier, Gemini), that data may be used to train future models. Even enterprise tiers vary in their data retention policies.

**Rule of thumb:** If you would not post it on a public forum, do not paste it into a public AI tool.

### Safer alternatives
- Use a privately deployed model or enterprise API tier with a data processing agreement
- Anonymise data before using it in a prompt (replace names with `[CUSTOMER]`, account numbers with `[ACC-XXXX]`)
- Use RAG pipelines where the data stays in your own infrastructure

---

## AI Ethics

### Bias and fairness
LLMs can reflect biases present in their training data. Prompts used in decisions affecting people (hiring, customer service prioritisation, credit) must be:
- Reviewed for discriminatory outputs
- Tested across diverse input scenarios
- Monitored in production for disparate outcomes

See [`evaluation/red-teaming-guide.md`](../evaluation/red-teaming-guide.md) for how to stress-test prompts.

### Transparency
- Do not use AI to impersonate a real person
- Do not use AI to generate fake reviews, testimonials, or social proof
- Disclose AI involvement where required by law or internal policy
- Do not represent AI output as expert professional advice (legal, medical, financial)

### Accountability
Every prompt in this library has an **Owner** field. That person or team is responsible for:
- Ensuring the prompt is used appropriately
- Reviewing outputs in production
- Updating the prompt when its behaviour degrades or the context changes

---

## Governance Summary

| Action | Requirement |
|--------|------------|
| Use an approved prompt from the library | No additional review needed |
| Create a new prompt for personal use | Follow CRISP; run testing checklist |
| Add a prompt to the shared library | Full review process — see `CONTRIBUTING.md` |
| Use AI for customer-facing output | Human review required before sending |
| Use AI for HR, legal, or financial decisions | Human sign-off mandatory |
| Use AI with any customer or employee data | Must use private/enterprise deployment only |

---

## Related

- [What Not to Include in Prompts](../guidelines/what-not-to-include.md)
- [Review and Approval Guidelines](../guidelines/review-and-approval.md)
- [Red-Teaming Guide](../evaluation/red-teaming-guide.md)
- [Code of Conduct](../CODE_OF_CONDUCT.md)
