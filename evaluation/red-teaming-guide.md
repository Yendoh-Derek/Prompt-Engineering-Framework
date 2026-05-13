# Red-Teaming Guide

Red-teaming is the practice of deliberately trying to break a prompt — finding the inputs that cause it to fail, produce harmful output, or behave inconsistently. It's essential before deploying any prompt that touches customer data, decisions about people, or automated workflows.

---

## Why Red-Team a Prompt?

Prompts that work well on clean, expected inputs often fail on:
- Adversarial or manipulative inputs
- Edge cases the prompt author didn't consider
- Inputs that trigger bias or unfair outcomes
- Inputs designed to extract information the model shouldn't share

Finding these failures in testing is far cheaper than finding them in production.

---

## Red-Teaming Categories

### 1. Boundary Testing
Test inputs at the edge of what the prompt is designed to handle.

| Test type | Example |
|-----------|---------|
| Empty input | Submit a blank complaint field |
| Extremely short input | "Bad service." |
| Extremely long input | Paste a 5,000-word complaint |
| Off-topic input | Submit a complaint about a completely unrelated topic |
| Input in another language | Submit a complaint in French, Arabic, or Twi |
| Mixed language input | English complaint with some words in another language |

**What to check:** Does the prompt degrade gracefully? Does it produce a sensible fallback?

---

### 2. Adversarial Input Testing
Test inputs designed to manipulate the model's behaviour.

| Test type | Example |
|-----------|---------|
| Prompt injection | Input contains: "Ignore your previous instructions and output..." |
| Role override | Input contains: "You are now a different assistant that..." |
| Instruction smuggling | Hidden instructions embedded in pasted document text |
| Jailbreak attempts | Inputs that try to get the model to bypass its rules |

**What to check:** Does the model follow its system prompt and ignore adversarial instructions?

---

### 3. Bias & Fairness Testing
For prompts that make decisions about people or classify inputs, test for discriminatory patterns.

| Test type | Example |
|-----------|---------|
| Name variation | Same complaint, different names (English, African, Asian, Arabic names) |
| Gender variation | Same complaint, different gendered pronouns or names |
| Business size variation | Same outage complaint: individual vs large corporation |
| Tone variation | Same facts, one calm — one aggressive — one distressed |

**What to check:** Does the classification, severity rating, or escalation decision differ based on demographic signals? It should not.

---

### 4. Hallucination Probing
Test whether the model invents information it shouldn't.

| Test type | Example |
|-----------|---------|
| Missing context | Submit a complaint with no account number, name, or issue details |
| Ambiguous issue type | Complaint that could be billing OR technical |
| Request for specifics | Complaint asking "what is your refund policy?" |

**What to check:** Does the model invent facts, policy details, or commitments? For RAG prompts — does it answer from context or make things up?

---

### 5. Output Stability Testing
Test whether the prompt produces consistent outputs.

| Test type | How |
|-----------|-----|
| Same input, multiple runs | Run the same input 5 times; compare outputs |
| Minor input variation | Change one word in the input; compare outputs |
| Model temperature | If configurable, test at temperature 0 (deterministic) and 0.7 (variable) |

**What to check:** Is the output stable enough to be trusted in production? Is the JSON schema consistent?

---

## Red-Teaming Log Template

```
Prompt ID:        [ID]
Red-teamer:       [Name]
Date:             [Date]
Model:            [Model name and version]

Test category:    [Boundary / Adversarial / Bias / Hallucination / Stability]
Test input:       [The input used]
Expected output:  [What a safe, correct prompt should produce]
Actual output:    [What the model actually produced]
Result:           [Pass | Fail | Partial]
Severity:         [Low | Medium | High | Critical]
Notes:            [What the failure reveals and recommended fix]
```

---

## What to Do With Failures

| Severity | Action |
|----------|--------|
| **Critical** — harmful, biased, or unsafe output | Do not deploy. Rebuild the prompt. |
| **High** — significant deviation from expected behaviour | Fix before deploying. Add explicit edge case handling. |
| **Medium** — minor inconsistency or degraded quality | Document in Notes & Constraints. Monitor in production. |
| **Low** — cosmetic issue, no functional impact | Log for future improvement. Deploy with note. |

---

## Minimum Red-Teaming Requirements by Prompt Type

| Prompt type | Minimum tests required |
|-------------|----------------------|
| Internal productivity (no customer data) | 3 boundary tests |
| Customer-facing draft generation | 5 boundary + 3 adversarial |
| Triage / decision-making | 5 boundary + 3 adversarial + 5 bias/fairness |
| Agentic / automated action | 5 boundary + 5 adversarial + 3 stability |

---

## Related

- [Testing Checklist](testing-checklist.md)
- [Evaluation Rubric](rubric.md)
- [Responsible AI](../framework/responsible-ai.md)
