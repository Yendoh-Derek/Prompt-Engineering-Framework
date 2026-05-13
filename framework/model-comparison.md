# Model Comparison — GPT vs Claude vs Gemini

This guide helps teams choose the right model for each use case. All models are capable — the differences are in their strengths, defaults, and integrations.

---

## At a Glance

| | **ChatGPT (GPT-4o)** | **Claude (Anthropic)** | **Gemini (Google)** |
|---|---|---|---|
| **Provider** | OpenAI | Anthropic | Google DeepMind |
| **Context window** | 128K tokens | 200K tokens | 1M tokens |
| **Best for** | General tasks, coding, broad knowledge | Long documents, nuanced reasoning, instruction-following | Google Workspace integration, multimodal tasks |
| **Strengths** | Versatile, large plugin/tool ecosystem, strong at code | Careful reasoning, follows instructions precisely, low hallucination rate | Native Google Docs/Sheets/Gmail integration, image and video understanding |
| **Watch out for** | Can over-explain; verbose by default | More cautious with sensitive topics; may decline some tasks | Weaker on complex multi-step code tasks |
| **Pricing model** | Pay per token (API) / subscription (ChatGPT) | Pay per token (API) / subscription (Claude.ai) | Pay per token (API) / subscription (Gemini Advanced) |

---

## When to Use Each

### Use GPT-4o when:
- You need broad general knowledge across many domains
- The task involves complex code generation or debugging
- You want access to a wide tool/plugin ecosystem
- You're building with OpenAI's Assistants API

### Use Claude when:
- You're working with long documents (contracts, reports, research papers)
- You need precise instruction-following with complex, multi-part prompts
- Safety and careful output are a priority (customer-facing, HR, legal)
- You're doing detailed analysis that requires nuanced reasoning

### Use Gemini when:
- Your team is already in Google Workspace (Docs, Sheets, Gmail, Drive)
- The task involves images, videos, or multimodal inputs
- You need a very large context window (e.g. processing entire codebases or books)
- You're building within Google Cloud infrastructure

---

## Prompting Differences

While the CRISP framework works across all three models, there are subtle differences worth knowing:

| | GPT-4o | Claude | Gemini |
|---|---|---|---|
| **Responds to role assignment** | Strong | Very strong | Moderate |
| **Follows format constraints** | Good | Excellent | Good |
| **Handles long context** | Good | Excellent | Excellent |
| **JSON / structured output** | Native support | Strong | Strong |
| **Refuses sensitive requests** | Moderate | Conservative | Moderate |

---

## Which Models Are Tested in This Library

Every prompt in this library documents which models it has been tested on. Look for the **Tested On** field in the metadata block of each prompt file.

Prompts marked `[Untested on X]` should be validated before deploying on that model.

---

## A Note on Model Updates

LLMs are updated frequently — sometimes with significant changes to behaviour. A prompt that works well on GPT-4o today may behave differently after an update.

Best practice:
- Re-test prompts after major model version releases
- Document the model version alongside test results where possible
- Use the [`evaluation/testing-checklist.md`](../evaluation/testing-checklist.md) after any model change

---

## Related

- [CRISP Framework](crisp-framework.md)
- [Evaluation Rubric](../evaluation/rubric.md)
- [Model Benchmarking Guide](../evaluation/model-benchmarking.md)
