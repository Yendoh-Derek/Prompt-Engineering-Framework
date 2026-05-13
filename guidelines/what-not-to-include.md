# What Not to Include in Prompts

This is the data safety policy for prompt creation. It applies to all prompts — whether used personally, shared with the team, or submitted to the library.

---

## The Governing Rule

> Public AI tools (ChatGPT, Claude.ai, Gemini) process your input on external servers.  
> Treat them like a public forum — not an internal system.

If you would not post something on a public message board, do not paste it into a public AI tool.

---

## Prohibited Content

### 🔴 Never include — under any circumstances

| Category | Examples |
|----------|----------|
| **Customer PII** | Full names, national ID numbers, passport numbers, phone numbers, email addresses, physical addresses, account numbers of real individuals |
| **Billing & financial data** | Account balances, payment history, transaction records, billing dispute details with identifying information |
| **Employee personal data** | Salaries, performance reviews, disciplinary records, medical or health information, personal contact details |
| **Legal matter details** | Active case information, settlement terms, litigation strategy, regulatory investigation details |
| **Credentials & secrets** | API keys, passwords, access tokens, private URLs, internal system credentials of any kind |
| **Call recordings / transcripts** | Verbatim content from customer calls or internal meetings that has not been consented for AI processing |

---

### 🟡 Use with caution — anonymise before use

These categories are acceptable if properly anonymised:

| Category | How to anonymise |
|----------|-----------------|
| Customer complaints | Replace name with `[CUSTOMER]`, account number with `[ACC-XXX]` |
| Employee feedback | Replace names with `[EMPLOYEE A]`, `[MANAGER B]` |
| Financial figures | Replace specific figures with ranges or `[FIGURE]` if the exact amount is sensitive |
| Internal documents | Remove names, dates, and project-specific identifiers before pasting |

**Anonymisation example:**

```
❌ "John Mensah, account #4872991, called on 14 March to complain about..."

✅ "A business customer ([CUSTOMER]) contacted us on [DATE] to complain about..."
```

---

## Prompts That Must Use Private/Enterprise Deployment Only

If your use case requires any of the following, you must use a privately deployed model or an enterprise API with a data processing agreement — not a public tool:

- Real customer data in any form
- Real employee data in any form
- Confidential financial records
- Documents under NDA
- Medical or health-related records

---

## Hardcoded Values to Avoid

Even in library prompts, never hardcode:
- Real organisation names (use placeholders like `[ORG_NAME]`)
- Real product pricing
- Real staff names or contact details
- Real customer names used as examples

---

## What to Do When You're Unsure

Ask: *"Would I be comfortable if this appeared on a public website?"*

- **Yes** → proceed
- **No** → anonymise, or move to a private deployment

If still unsure, escalate to the prompt library owner or your AI governance lead before proceeding.

---

## Related

- [Responsible AI](../framework/responsible-ai.md)
- [Review and Approval](review-and-approval.md)
- [Code of Conduct](../CODE_OF_CONDUCT.md)
