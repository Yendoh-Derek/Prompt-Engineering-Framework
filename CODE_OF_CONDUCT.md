# Code of Conduct & Responsible AI Policy

This framework is built for teams using AI to do real work. With that comes real responsibility.

---

## Our Commitment

We are committed to maintaining a framework that:
- Promotes safe, ethical, and responsible use of AI
- Protects individuals' privacy and data rights
- Produces outputs that are honest, fair, and auditable
- Does not facilitate harm, discrimination, or deception

---

## Responsible AI Principles

### 1. Human oversight always
AI outputs in this library are tools to assist humans — not replace human judgement. Every high-stakes output (customer-facing responses, HR decisions, financial summaries) must be reviewed by a human before use.

### 2. No sensitive data in prompts
Never include the following in any prompt submitted to a public or third-party AI service:
- Customer personally identifiable information (PII): names, ID numbers, phone numbers, addresses
- Financial account data: balances, transaction history, billing details
- Employee personal data: salaries, performance records, disciplinary history
- Legal matter details: case numbers, settlement terms, litigation strategy
- API keys, passwords, or access credentials
- Confidential business strategy or unpublished pricing

→ See [`guidelines/what-not-to-include.md`](guidelines/what-not-to-include.md) for the full policy.

### 3. Transparency about AI use
When AI assists in producing content that will be shared externally, the receiving party should be aware (where applicable and required by law or policy) that AI was involved.

### 4. No fabrication or misrepresentation
Prompts must not be designed to make an AI model impersonate a real person, fabricate citations or evidence, produce misleading statistics, or deceive users about the nature of a system.

### 5. Bias awareness
Prompts should be reviewed for outputs that could produce biased, discriminatory, or unfair results — particularly in use cases touching HR, credit, or customer decisions. See [`evaluation/red-teaming-guide.md`](evaluation/red-teaming-guide.md).

---

## Community Standards

Contributors to this repository agree to:
- Be respectful and constructive in pull requests and issues
- Not submit prompts designed to circumvent AI safety measures
- Not submit prompts for harmful, illegal, or deceptive purposes
- Credit sources and prior work where applicable

---

## Reporting Concerns

If you identify a prompt in this library that violates these principles, open a GitHub Issue with the label `ethics-concern` or contact the maintainer directly at yendohderek@gmail.com.

All reports will be reviewed within 5 business days.

---

## Enforcement

Contributions that violate this policy will be rejected. Repeated violations will result in removal from the contributor list.

---

*This policy is adapted from widely accepted responsible AI principles including those published by the Partnership on AI and the EU AI Act framework.*
