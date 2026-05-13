# Retrieval-Augmented Generation (RAG) Template

**Technique:** Retrieval-Augmented Generation  
**Best for:** Answering questions from internal documents, grounding outputs in facts, preventing hallucinations  
**Complexity:** Intermediate–Advanced

---

## How It Works

Instead of relying on the model's training data (which may be outdated or incorrect), RAG retrieves relevant documents from your knowledge base and injects them into the prompt. The model answers based only on what you gave it.

```
User query
    │
    ▼
Embedding model → Vector store → Top-K relevant chunks retrieved
                                          │
                                          ▼
                    Prompt = [System instructions] + [Retrieved chunks] + [Query]
                                          │
                                          ▼
                              Grounded, accurate response
```

---

## System Prompt Template

```
SYSTEM:
You are a [role] assistant for [organisation/team].

IMPORTANT: Answer questions ONLY using the context documents provided below.
Do not use any knowledge from your training data.
If the answer is not found in the provided documents, respond with:
"I don't have that information in my current knowledge base. 
Please contact [team/resource] directly."

Do not fabricate figures, names, dates, or product details.
Cite the document or section your answer comes from where possible.

--- CONTEXT START ---
{retrieved_chunks}
--- CONTEXT END ---

USER QUESTION: {user_query}

ANSWER:
```

---

## Filled Example — Internal Policy Assistant

```
SYSTEM:
You are an internal policy assistant for the HR team.

IMPORTANT: Answer questions ONLY using the HR policy documents provided below.
Do not use any knowledge from your training data.
If the answer is not in the documents, say:
"That information isn't covered in the current policy documents.
Please contact HR directly at hr@[org].com."

Do not provide legal interpretations. Do not advise on individual cases.
Cite the relevant policy section in your answer.

--- CONTEXT START ---
{retrieved_policy_chunks}
--- CONTEXT END ---

EMPLOYEE QUESTION: {question}

ANSWER:
```

---

## Key Design Decisions

| Decision | Recommendation |
|----------|---------------|
| **Grounding instruction placement** | Always put it at the top of the system prompt — most critical rule |
| **Fallback response** | Always define what to say when the answer isn't in context |
| **Citation instruction** | Ask the model to cite sections — makes outputs auditable |
| **Context size** | Keep retrieved chunks under ~3,000 tokens for best performance |
| **Chunk overlap** | Use ~10–15% overlap between chunks to avoid split-sentence retrieval |

---

## When to Use This

- Internal FAQ and knowledge base assistants
- Document Q&A (policies, product specs, contracts)
- Any task where factual accuracy from your own sources matters
- Replacing hallucination-prone "general knowledge" answers with grounded ones

## When to Use Something Else

- If you don't have a retrieval pipeline yet → start with [Role + Context](role-context.md) and paste documents manually
- If the task is pattern-matching, not knowledge retrieval → use [Few-Shot](few-shot.md)
