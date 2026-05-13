# 🧠 Prompt Engineering Framework

> A reusable, production-grade prompt engineering framework for teams and organisations — built for consistency, collaboration, and scale.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Contributions Welcome](https://img.shields.io/badge/contributions-welcome-brightgreen.svg)](CONTRIBUTING.md)
[![Maintained by](https://img.shields.io/badge/maintained%20by-Yendoh--Derek-navy)](https://github.com/Yendoh-Derek)

---

## What This Is

Most teams use AI inconsistently — different people writing different prompts for the same task, outputs varying wildly, no shared standards, no way to improve over time.

This framework fixes that.

It gives your team:
- A **shared language** for thinking about prompts (the CRISP Framework)
- **Reusable templates** for every major prompting technique
- A **prompt library** organised by department and use case
- **Guidelines** for writing, reviewing, and governing AI use
- An **evaluation rubric** for measuring prompt quality
- A **contribution workflow** so the library grows with your team

## Topics
- Prompt engineering
- AI governance
- Prompt templates
- Customer service
- Operations
- HR
- Marketing
- Finance
- Engineering
- Workflow automation

---

## Who This Is For

- Teams adopting AI tools for the first time
- Organisations building internal AI capability
- AI leads and prompt engineers setting team-wide standards
- Anyone who wants to move beyond copy-pasting into ChatGPT

---

## Quick Start

### 1. Understand the framework
Start with [`framework/crisp-framework.md`](framework/crisp-framework.md) — the 5-part model that underpins every prompt in this library.

### 2. Pick a template
Browse [`/templates`](templates/) for the technique that fits your task:
- Writing a triage or decision tool? → [`chain-of-thought.md`](templates/chain-of-thought.md)
- Classifying or routing inputs? → [`few-shot.md`](templates/few-shot.md)
- Grounding AI in your documents? → [`rag.md`](templates/rag.md)

### 3. Find or add a prompt
Browse [`/prompt-library`](prompt-library/) by department. If your use case isn't there yet, use the schema in [`CONTRIBUTING.md`](CONTRIBUTING.md) to add it.

### 4. Evaluate before deploying
Run your prompt through the [`evaluation/testing-checklist.md`](evaluation/testing-checklist.md) before using it in a live workflow.

---

## Repo Structure

```
prompt-engineering-framework/
│
├── framework/              # Core concepts: CRISP, prompt anatomy, model comparison
├── guidelines/             # Writing standards, tone, data safety, versioning
├── templates/              # Reusable prompt templates by technique
├── prompt-library/         # Prompts organised by department / use case
│   ├── customer-service/
│   ├── operations/
│   ├── hr/
│   ├── marketing/
│   ├── finance/
│   └── engineering/
├── evaluation/             # Rubric, testing checklist, red-teaming guide
├── examples/               # End-to-end worked examples per industry context
└── docs/                   # Glossary, FAQ, quick-start, training guide
```

---

## The CRISP Framework

Every prompt in this library is built using **CRISP** — a 5-part model for writing prompts that produce consistent, high-quality outputs:

| Letter | Element | What it does |
|--------|---------|--------------|
| **C** | Context | Sets the scene — who is this for, what's the situation? |
| **R** | Role | Tells the model who to be |
| **I** | Instruction | States the exact task clearly |
| **S** | Specificity | Adds constraints: length, format, audience |
| **P** | Persona | Defines the tone and output format |

→ Full documentation: [`framework/crisp-framework.md`](framework/crisp-framework.md)

---

## Prompt Library Coverage

| Department | Status | Prompts |
|------------|--------|---------|
| Customer Service |  Active | Complaint triage, Email response, Escalation decision |
| Operations |  Active | Incident summary, SLA breach alert, Ticket classification |
| HR |  Active | Interview question builder, Job description generator, Policy summary |
| Marketing |  Active | Campaign brief generator, Email subject line tester, Social copy writer |
| Finance |  Active | Budget variance explainer, Report summariser |
| Engineering |  Active | Bug report formatter, Code review assistant, Documentation generator |
| Engineering |  Coming Soon | — |

---

## Contributing

Contributions are welcome. See [`CONTRIBUTING.md`](CONTRIBUTING.md) for the full process — including the prompt schema, review checklist, and how to submit a pull request.

---

## Author

**Derek Yendoh** — AI/ML Engineer  
[github.com/Yendoh-Derek](https://github.com/Yendoh-Derek) · [LinkedIn](https://www.linkedin.com/in/derek-yendoh-4a6174275) · yendohderek@gmail.com

---

## License

MIT — free to use, adapt, and build on. See [`LICENSE`](LICENSE) for details.
