# Prompt Anatomy

Understanding how a prompt is structured at the technical level helps you write better ones and diagnose failures faster.

---

## The Two Layers of a Prompt

Most production AI interactions have two layers:

### 1. System Prompt
The system prompt is set by the developer or team lead. It establishes:
- The model's role and persona
- Persistent context (what org, what team, what constraints)
- Rules the model must always follow
- Output format requirements

The user never sees the system prompt — it runs silently in the background on every interaction.

### 2. User Message
The user message is what the end-user types. It contains:
- The specific task or question for this interaction
- Any relevant data, documents, or context for this particular request

---

## Anatomy of a Well-Structured System Prompt

```
[ROLE DEFINITION]
You are a [role] at [organisation/context].

[PERSISTENT CONTEXT]
[Background information that applies to every interaction]

[RULES & CONSTRAINTS]
Always:
- [Rule 1]
- [Rule 2]

Never:
- [Rule 1]
- [Rule 2]

[OUTPUT FORMAT]
Respond in [format]. Keep responses [length constraint].
Use [tone] language appropriate for [audience].

[GROUNDING INSTRUCTION — if RAG]
Answer ONLY using the context documents provided. If the 
information is not in the documents, say so — do not guess.
```

---

## The Role of Tokens

Everything you send to an LLM — your system prompt, user message, conversation history, and retrieved documents — consumes **tokens**.

**Token basics:**
- 1 token ≈ 0.75 words in English
- A typical sentence is 15–25 tokens
- Models have a **context window** — the maximum tokens they can process at once

| Model | Context Window |
|-------|---------------|
| GPT-4o | 128K tokens |
| Claude Sonnet 3.5 | 200K tokens |
| Gemini 1.5 Pro | 1M tokens |

**Practical implications:**
- Long system prompts reduce the space available for documents and conversation history
- For RAG use cases, keep system prompts concise to maximise retrieval space
- Very long conversations may cause early context to be "forgotten"

---

## Prompt Components Reference

| Component | Where it lives | Who sets it | Purpose |
|-----------|---------------|-------------|---------|
| System prompt | System layer | Team / developer | Persistent rules and persona |
| User message | User layer | End user | Specific task per interaction |
| Retrieved context | Injected into prompt | RAG pipeline | Grounding facts from documents |
| Conversation history | Accumulated | Both | Continuity across turns |
| Output parser | Post-processing | Developer | Extracts structured data from output |

---

## Common Failure Points

| Symptom | Likely Cause | Fix |
|---------|-------------|-----|
| Generic, off-brand output | Missing role definition | Add R from CRISP |
| Wrong format or length | Missing specificity constraints | Add S from CRISP |
| Hallucinated facts | No grounding instruction | Add RAG or explicit "only use provided context" rule |
| Inconsistent behaviour | Conflicting instructions | Audit system prompt for contradictions |
| Model ignores rules | Rules buried at the end | Move critical constraints to top of system prompt |
| Output truncated | Context window full | Shorten system prompt; reduce history |

---

## Related

- [CRISP Framework](crisp-framework.md)
- [RAG Template](../templates/rag.md)
- [Writing Guidelines](../guidelines/writing-guidelines.md)
