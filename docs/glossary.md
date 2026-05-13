# Glossary

Plain-language definitions of terms used throughout this framework.

---

**Agent / AI Agent**
An AI system that can take sequences of actions autonomously — calling tools, making decisions, and completing multi-step tasks — rather than just responding to a single prompt. See [`templates/agentic-workflow.md`](../templates/agentic-workflow.md).

---

**Chain-of-Thought (CoT)**
A prompting technique where you instruct the model to reason step-by-step before giving a final answer. Produces more accurate and auditable results on complex reasoning tasks. See [`templates/chain-of-thought.md`](../templates/chain-of-thought.md).

---

**Context Window**
The maximum amount of text (measured in tokens) that a model can process in a single interaction. Content outside this window is "forgotten". GPT-4o: 128K tokens. Claude Sonnet: 200K. Gemini 1.5 Pro: 1M.

---

**CRISP Framework**
The 5-part prompt structure used throughout this library: **C**ontext, **R**ole, **I**nstruction, **S**pecificity, **P**ersona. See [`framework/crisp-framework.md`](../framework/crisp-framework.md).

---

**Embedding**
A numerical representation of text that captures its meaning. Used in RAG systems to find documents that are semantically similar to a user's query, even if the exact words don't match.

---

**Few-Shot Prompting**
Providing the model with 2–5 labelled input/output examples before the actual query, so it learns the desired pattern without retraining. See [`templates/few-shot.md`](../templates/few-shot.md).

---

**Grounding**
The practice of anchoring a model's output to specific, provided documents or data rather than its training knowledge. Reduces hallucinations. Achieved via RAG or by pasting context directly into the prompt.

---

**Hallucination**
When an LLM generates plausible-sounding but factually incorrect information. The model does not "know" it is wrong — it simply predicts the most statistically likely continuation of the text.

---

**JSON Prompting**
Instructing the model to return output as a valid JSON object, enabling the output to be parsed and used by other software systems. See [`templates/structured-output.md`](../templates/structured-output.md).

---

**LLM (Large Language Model)**
A type of AI model trained on vast amounts of text to generate, summarise, classify, and reason about language. Examples: GPT-4o, Claude, Gemini.

---

**MCP (Model Context Protocol)**
An open standard that allows AI models to connect to external tools and services (Jira, ServiceNow, Slack, Google Docs, etc.) so they can read data and take actions beyond generating text.

---

**Prompt**
The input you send to an AI model — including instructions, context, examples, and data. The quality of the prompt is the primary determinant of output quality.

---

**Prompt Chain**
A sequence of prompts where the output of one step becomes the input to the next. Used for complex multi-step tasks. See [`templates/prompt-chain.md`](../templates/prompt-chain.md).

---

**Prompt Engineering**
The practice of designing and refining prompts to produce consistent, accurate, and safe AI outputs at scale.

---

**Prompt Library**
A shared, documented collection of tested prompts organised by use case. This repository is a prompt library.

---

**RAG (Retrieval-Augmented Generation)**
A technique where relevant documents are retrieved from a knowledge base and injected into the prompt, grounding the model's response in your actual data rather than its training. See [`templates/rag.md`](../templates/rag.md).

---

**Red-Teaming**
Deliberately testing a prompt with adversarial, edge-case, and bias-probing inputs to find failure modes before deployment. See [`evaluation/red-teaming-guide.md`](../evaluation/red-teaming-guide.md).

---

**Self-Consistency**
Running the same prompt multiple times and taking the majority answer. Reduces variance on complex reasoning tasks.

---

**System Prompt**
The background instructions set by a developer or team lead that apply to every interaction. The end user doesn't see it. It defines the model's role, rules, and constraints.

---

**Temperature**
A model parameter (0–1 or 0–2 depending on the model) that controls output randomness. Temperature 0 = deterministic and consistent. Higher temperature = more creative but less predictable. For production prompts, use temperature 0 or close to it.

---

**Token**
The unit LLMs use to process text. Roughly 0.75 words in English. Every character, space, and punctuation mark contributes to token count. Token count affects cost, speed, and context window usage.

---

**Vector Store**
A database that stores text embeddings, allowing fast similarity search. Used in RAG pipelines to find the most relevant document chunks for a given query. Examples: FAISS, Pinecone, Chroma, pgvector.

---

**Zero-Shot Prompting**
Asking the model to perform a task without any examples — relying entirely on the instructions in the prompt. Works well for simple, well-defined tasks. For pattern-matching tasks, use few-shot instead.
