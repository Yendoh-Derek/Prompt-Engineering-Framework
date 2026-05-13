# What Is Prompt Engineering?

## The Short Answer

Prompt engineering is the practice of designing and refining the instructions you give to an AI model to get consistently useful, accurate, and safe outputs.

It is not magic. It is not guesswork. It is a skill — and like any skill, it can be taught, standardised, and improved over time.

---

## Why It Matters for Organisations

Most teams that adopt AI tools underperform not because the AI is bad — but because the prompts are vague, inconsistent, or unreviewed.

The same task given to the same model can produce dramatically different results depending on how the prompt is written:

| Prompt Quality | Typical Outcome |
|----------------|-----------------|
| Vague | Generic, unusable output |
| Inconsistent | Different results each time — unreliable |
| Ungrounded | Hallucinated facts and invented details |
| Well-structured | Specific, consistent, auditable output |

Prompt engineering solves this at the team level — not just for individuals.

---

## What Good Prompts Do

A well-engineered prompt:
1. Gives the model enough **context** to understand the situation
2. Assigns a clear **role** so the model adopts the right voice and knowledge frame
3. States a precise **instruction** with no ambiguity
4. Applies **constraints** on format, length, and audience
5. Specifies the **persona** and output style expected

This is the basis of the [CRISP Framework](crisp-framework.md) used throughout this library.

---

## What Prompt Engineering Is Not

- It is not fine-tuning or training a model
- It is not programming or writing code (though it can involve both)
- It is not a one-time task — prompts should be tested, versioned, and maintained
- It is not a replacement for human judgement on high-stakes decisions

---

## The Lifecycle of a Prompt

```
Draft → Test → Review → Deploy → Monitor → Update
```

1. **Draft** — write the prompt using the CRISP framework and a relevant template
2. **Test** — run it against realistic inputs, check outputs for accuracy and consistency
3. **Review** — run through the evaluation rubric and testing checklist
4. **Deploy** — add to the prompt library with full documentation
5. **Monitor** — track outputs in production; flag degradation after model updates
6. **Update** — version-bump when the prompt is modified; log changes in the changelog

---

## Next Steps

- Read the [CRISP Framework](crisp-framework.md)
- Understand [Prompt Anatomy](prompt-anatomy.md)
- Browse [Templates](../templates/) to find the right technique for your task
