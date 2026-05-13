# Review and Approval Guidelines

Not every AI output needs formal review — but some do. This guide defines when review is required and who is responsible.

---

## Review Tiers

### Tier 1 — No review required
- Internal drafts for personal productivity (summarising your own notes, drafting an internal message for you to review and send)
- Exploratory or experimental prompts not yet in the library
- Outputs that never leave the individual user

### Tier 2 — Self-review required
- Prompts added to the personal or team workspace but not the shared library
- Outputs shared internally (within the team) before any action is taken
- Use the [testing checklist](../evaluation/testing-checklist.md) as your self-review guide

### Tier 3 — Peer review required
- Any prompt submitted to the shared prompt library
- Outputs used to inform internal decisions (reporting, planning, analysis)
- New prompt templates proposed for the `/templates` directory

### Tier 4 — Lead / governance review required
- **Customer-facing outputs** — any AI-generated content sent to a customer must be reviewed and approved by a human agent before sending
- **HR-related outputs** — job descriptions, interview questions, performance summaries
- **Financial outputs** — budget summaries, variance explanations, forecast commentary
- **Legal or compliance outputs** — policy interpretations, contract summaries, regulatory communications
- **Any output used to make a decision about a person**

---

## Review Checklist (Tier 3 & 4)

Before approving a prompt or output:

- [ ] Does the output accurately reflect the source material or instructions?
- [ ] Is there any hallucinated information (invented facts, names, figures)?
- [ ] Does the tone match the intended audience and context?
- [ ] Does the output contain any PII or sensitive data?
- [ ] Is the output free of bias or discriminatory language?
- [ ] Has the prompt been tested on the target model?
- [ ] Is the prompt documented with the full schema?

---

## Escalation

If a reviewer is unsure whether to approve, escalate to the prompt library owner. Do not deploy in uncertainty.

---

## Related

- [Testing Checklist](../evaluation/testing-checklist.md)
- [Responsible AI](../framework/responsible-ai.md)
- [What Not to Include](what-not-to-include.md)
