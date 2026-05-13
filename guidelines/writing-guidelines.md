# Prompt Writing Guidelines

These guidelines apply to every prompt written for team use. Individual one-off prompts don't need to follow all of these — but anything entering the shared library must.

---

## 1. Always Start with the CRISP Framework

Before writing a single word, ask yourself:
- What **context** does the model need?
- What **role** should it play?
- What is the exact **instruction**?
- What **constraints** apply (length, format, audience)?
- What **persona** and output structure do I want?

→ See [`framework/crisp-framework.md`](../framework/crisp-framework.md)

---

## 2. Be Explicit, Not Implicit

LLMs do not infer intent well. Say what you mean.

| ❌ Implicit | ✅ Explicit |
|-------------|-------------|
| "Make it better" | "Rewrite this to be more concise. Target: under 50 words." |
| "Summarise this" | "Summarise this in 3 bullet points. Each bullet should be one sentence." |
| "Write a response" | "Write a professional email response in under 100 words, suitable for an enterprise customer." |

---

## 3. Put Critical Instructions at the Top

Models pay more attention to instructions at the beginning of a prompt. If there's a rule the model must never break, put it first — not buried in the middle.

```
IMPORTANT: Answer ONLY using the context documents provided below.
Do not use any external knowledge. If the answer is not in the documents, 
say: "I don't have that information available."

[context documents here]

USER QUESTION: {query}
```

---

## 4. Use Positive Instructions, Not Just Negative Ones

Telling a model what NOT to do is less effective than telling it what TO do.

| ❌ Negative only | ✅ Positive + Negative |
|-----------------|----------------------|
| "Don't be too long" | "Keep the response under 60 words. Do not exceed two sentences." |
| "Don't sound robotic" | "Write in a warm, conversational tone. Do not use corporate jargon." |

---

## 5. Format Instructions Clearly

Use structure to make your prompt readable and parseable — for humans and models.

**Good formatting practices:**
- Use ALL CAPS section labels for major prompt sections: `CONTEXT:`, `INSTRUCTION:`, `FORMAT:`
- Use numbered steps for multi-step tasks
- Use triple backticks for code or structured output examples
- Separate sections with blank lines

---

## 6. Include a Concrete Example Where Possible

If you know what good output looks like, show it. An example is worth more than a description.

```
EXAMPLE OUTPUT FORMAT:
Category: TECHNICAL
Confidence: High
Suggested action: Route to Level 2 Support
```

---

## 7. Define Edge Cases Explicitly

Don't rely on the model to handle edge cases gracefully. Specify what it should do when things go wrong.

```
If the customer's message is unclear, respond with:
"Thank you for reaching out. Could you please clarify [specific question] 
so we can assist you better?"

If the complaint involves a potential legal claim, respond with:
"Thank you for bringing this to our attention. A senior member of our team 
will contact you within 24 hours."
```

---

## 8. Version and Document Every Prompt

Before submitting to the library:
- Assign an ID using the department prefix (e.g. `CS-003`)
- Document the models it was tested on
- Write at least one example input and output
- Note what the prompt should NOT be used for

→ See full schema in [`CONTRIBUTING.md`](../CONTRIBUTING.md)

---

## 9. Test Before Deploying

Every prompt must pass the testing checklist before it goes into the library or a production workflow.

→ [`evaluation/testing-checklist.md`](../evaluation/testing-checklist.md)

---

## 10. Review After Model Updates

Model behaviour can change after updates. If you notice a prompt underperforming, check:
1. Has the underlying model been updated?
2. Has the context or use case changed?
3. Are the instructions still specific enough?

Update the version, document the change in the prompt's changelog, and re-run the testing checklist.
