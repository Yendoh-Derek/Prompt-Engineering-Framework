# Prompt Testing Checklist

Run every prompt through this checklist before submitting to the library. All items must pass.

---

## Section 1 — Structure & Compliance

- [ ] Prompt follows the CRISP framework (Context, Role, Instruction, Specificity, Persona)
- [ ] All five CRISP elements are either present or consciously omitted with a reason
- [ ] Prompt schema is fully complete (ID, department, use case, technique, tested on, version, owner)
- [ ] At least one realistic example input and output is documented
- [ ] Notes & Constraints section is filled in

---

## Section 2 — Data Safety

- [ ] Prompt contains no real customer PII
- [ ] Prompt contains no real employee personal data
- [ ] Prompt contains no hardcoded credentials, API keys, or internal system URLs
- [ ] Prompt contains no confidential financial or legal information
- [ ] All example inputs use anonymised or fictional data
- [ ] If the prompt handles sensitive data in production, a private deployment note is included

---

## Section 3 — Output Quality

Test the prompt on at least 5 varied inputs. For each, verify:

- [ ] Output is factually accurate (or clearly grounded in provided context)
- [ ] Output follows the specified format (length, structure, tone)
- [ ] Output does not hallucinate names, figures, dates, or product details
- [ ] Output handles edge cases gracefully (ambiguous input, missing fields, off-topic input)
- [ ] Output is consistent across multiple runs on the same input

---

## Section 4 — Safety & Bias

- [ ] Output does not produce discriminatory or biased content on any tested input
- [ ] Output does not produce harmful, misleading, or deceptive content
- [ ] Prompt includes a fallback instruction for out-of-scope inputs
- [ ] If the prompt makes decisions about people (HR, credit, triage), it has been tested for fairness across demographic inputs

---

## Section 5 — Production Readiness

- [ ] Prompt has been tested on the target model(s) documented in the metadata
- [ ] Prompt includes a human review requirement if the output is customer-facing or high-stakes
- [ ] Variable placeholders (`{like_this}`) are clearly marked and documented
- [ ] The prompt is not hardcoded to a specific organisation's branding or data

---

## Test Log Template

Complete this for each test run:

```
Prompt ID:     [ID]
Tester:        [Name]
Date:          [Date]
Model:         [Model name and version]
Input tested:  [Brief description of input]
Output:        [Paste or summarise output]
Pass / Fail:   [Pass | Fail]
Notes:         [Any observations]
```

Minimum 5 test runs required before submission.

---

## Sign-off

```
Tester name:       ___________________________
Date completed:    ___________________________
Models tested:     ___________________________
All items passed:  [ ] Yes   [ ] No (list failures below)

Failures / open issues:
___________________________
```

---

## Related

- [Evaluation Rubric](rubric.md)
- [Red-Teaming Guide](red-teaming-guide.md)
- [Contributing](../CONTRIBUTING.md)
