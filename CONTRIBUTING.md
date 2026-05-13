# Contributing to the Prompt Engineering Framework

Thank you for contributing. Every prompt added makes this library more useful for the whole team.

---

## What You Can Contribute

- **New prompts** — add a prompt to an existing department or propose a new department
- **Improvements** — refine an existing prompt with better instructions, examples, or constraints
- **Templates** — propose a new reusable template for a technique not yet covered
- **Documentation** — improve the framework docs, glossary, or guidelines
- **Bug reports** — flag a prompt that produces poor or inconsistent output

---

## Before You Start

1. Read [`framework/crisp-framework.md`](framework/crisp-framework.md) — all prompts must follow the CRISP structure
2. Read [`guidelines/writing-guidelines.md`](guidelines/writing-guidelines.md) — quality and consistency standards
3. Read [`guidelines/what-not-to-include.md`](guidelines/what-not-to-include.md) — data safety rules
4. Run your prompt through [`evaluation/testing-checklist.md`](evaluation/testing-checklist.md) before submitting

---

## Prompt Schema

Every prompt file in `/prompt-library` must use this exact schema:

```markdown
# [Prompt Name]

## Metadata
- **ID:** [DEPT-NNN] e.g. CS-001
- **Department:** [Department name]
- **Use Case:** [One-line description]
- **Technique:** [CoT / Few-Shot / RAG / Role+Context / Structured Output / Other]
- **Tested On:** [e.g. GPT-4o, Claude Sonnet 3.5]
- **Version:** [e.g. 1.0]
- **Owner:** [Team or role responsible]
- **Last Updated:** YYYY-MM-DD

## Problem Statement
What problem does this prompt solve? Why does it exist?

## Prompt

```
[Full prompt text here — system prompt, user message, or both]
```

## Example Input
[A realistic sample input a user might provide]

## Example Output
[The expected or ideal model output for the example input above]

## Notes & Constraints
- What this prompt works well for
- What it should NOT be used for
- Edge cases to watch out for
- When to escalate to a human instead

## Changelog
| Version | Date | Change |
|---------|------|--------|
| 1.0 | YYYY-MM-DD | Initial version |
```

---

## Department Prefixes

Use these ID prefixes when naming your prompt:

| Department | Prefix |
|------------|--------|
| Customer Service | `CS-` |
| Operations | `OPS-` |
| HR | `HR-` |
| Marketing | `MKT-` |
| Finance | `FIN-` |
| Engineering | `ENG-` |

---

## Contribution Workflow

### Step 1 — Fork and branch
```bash
git clone https://github.com/Yendoh-Derek/prompt-engineering-framework.git
cd prompt-engineering-framework
git checkout -b add/cs-004-refund-response
```

### Step 2 — Create your file
Place your file in the correct department folder:
```
prompt-library/customer-service/refund-response.md
```

### Step 3 — Run the testing checklist
Before submitting, verify your prompt against [`evaluation/testing-checklist.md`](evaluation/testing-checklist.md).

### Step 4 — Open a Pull Request
- Title format: `[DEPT-NNN] Short description` e.g. `[CS-004] Refund response drafting`
- Description: include the use case, technique used, and models tested on
- Link to the testing checklist results

### Step 5 — Review
All prompts are reviewed against the evaluation rubric before merging. Reviewer feedback will be left inline on the PR.

---

## Prompt Quality Bar

To be merged, a prompt must:
- Follow the CRISP framework
- Pass all items on the testing checklist
- Have at least one realistic example input and output
- Not contain any PII, sensitive data, or hardcoded credentials
- Be tested on at least one LLM and documented

---

## Questions?

Open a GitHub Issue with the label `question` or reach out to the maintainer directly.
