# Frequently Asked Questions

---

**Q: Do I need to use all five CRISP elements every time?**

Not always. For quick personal tasks, C + I + S is usually enough. For any prompt entering the shared library or used in a production workflow, all five should be present or consciously explained as omitted.

---

**Q: Can I paste customer emails directly into ChatGPT or Claude?**

Not if they contain customer names, account numbers, addresses, or any personally identifying information. Anonymise first — replace real names with `[CUSTOMER]`, account numbers with `[ACC-XXX]`. See [What Not to Include](../guidelines/what-not-to-include.md).

---

**Q: How do I know which AI model to use?**

See the [Model Comparison](../framework/model-comparison.md) guide. Short version: Claude for document analysis and careful reasoning, GPT-4o for code and broad tasks, Gemini for Google Workspace integration. For most prompts in this library, any of the three will work.

---

**Q: The AI gave me a wrong answer. What should I do?**

1. Check if the prompt is grounded — did you provide the source document or rely on the model's training knowledge?
2. Check if the instructions are specific enough — vague prompts produce vague outputs
3. Try adding: `"If you don't know, say so. Do not guess."`
4. If the prompt is from the library, open a GitHub Issue with the label `prompt-failure` and include the input and output

---

**Q: Can I use AI output directly in customer communications?**

Only after human review. AI-generated customer-facing content must be reviewed and approved by an agent before it is sent. This is a mandatory step — not optional.

---

**Q: How do I contribute a prompt to the library?**

See [CONTRIBUTING.md](../CONTRIBUTING.md) for the full process. In short: use the schema, test it, open a Pull Request.

---

**Q: What is RAG and do I need it?**

RAG (Retrieval-Augmented Generation) grounds the model's answers in your actual documents instead of its training data. You need it when accuracy from your specific knowledge base matters — product FAQs, policy Q&A, technical support. See the [RAG template](../templates/rag.md).

---

**Q: The model keeps ignoring my length constraints. How do I fix this?**

Be more explicit. Instead of "keep it short", say "respond in exactly 2 sentences. Do not exceed 50 words." If the model still doesn't comply, move the constraint to the very top of the system prompt.

---

**Q: How often should prompts be reviewed and updated?**

- After any major model version release
- If you notice output quality degrading
- If the business rules or context the prompt relies on change
- At minimum, annually for all production prompts

---

**Q: Can I use this framework with open-source models (LLaMA, Mistral, etc.)?**

Yes. The CRISP framework and templates work with any instruction-tuned LLM. Performance will vary — run the prompts through the [testing checklist](../evaluation/testing-checklist.md) on your target model before deploying.

---

**Q: What does "temperature" mean and should I care?**

Temperature controls how random or creative the model's output is. For production prompts where consistency matters (triage, classification, structured output), use temperature 0 or close to it. For creative tasks, higher temperatures produce more varied results. Most API integrations let you set this as a parameter.
