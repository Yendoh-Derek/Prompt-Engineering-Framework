# Team Training Guide

A structured guide for onboarding team members to prompt engineering using this framework. Designed for a facilitator running a 90-minute workshop, or for self-paced learning.

---

## Learning Objectives

By the end of this training, participants will be able to:
1. Explain what LLMs are and why prompt quality matters
2. Apply the CRISP framework to any AI task
3. Use the prompt library to find and apply existing prompts
4. Write a basic prompt from a template
5. Know when AI output needs human review

---

## Workshop Agenda (90 minutes)

| Time | Activity | Format |
|------|----------|--------|
| 0:00–0:10 | Icebreaker: "What's one thing you've tried to use AI for this week?" | Group discussion |
| 0:10–0:20 | How LLMs work — plain language (no jargon) | Facilitator-led |
| 0:20–0:35 | The CRISP Framework — live demo with before/after examples | Interactive |
| 0:35–0:55 | Hands-on exercise: Rewrite 2 weak prompts using CRISP (pairs) | Pair work |
| 0:55–1:10 | Prompt library walkthrough — how to find and use existing prompts | Facilitator demo |
| 1:10–1:20 | Responsible AI — what not to put in a prompt | Facilitator-led |
| 1:20–1:30 | Wrap-up, next steps, Q&A | Group |

---

## Module 1 — How LLMs Work

**Key concepts to cover:**
- An LLM is a sophisticated pattern-completion engine — not a thinking machine
- It predicts the most likely next token based on everything it has seen
- It has a context window (short-term memory limit)
- It can and does hallucinate — confidently and without warning

**Analogy to use:**
> "Think of it like a very well-read autocomplete. It has read the internet, and it finishes your sentences based on what usually comes next. It doesn't verify — it predicts."

**Key takeaway:** The model is only as good as the instructions you give it.

---

## Module 2 — The CRISP Framework

**Live demo script:**

1. Open your AI tool of choice (ChatGPT / Claude / Gemini)
2. Type the weak prompt: `"Write a response to an unhappy customer"`
3. Show the output — generic, unusable
4. Now apply CRISP:

```
C: We are a telecoms company. A business customer's internet has been 
   down for 6 hours and they are losing revenue.
R: You are a senior customer service agent.
I: Write a professional, empathetic response that acknowledges the issue 
   and commits to a resolution update within 2 hours.
S: Under 80 words. One paragraph. No jargon.
P: Warm, professional tone. Sign off: "Kind regards, [Agent Name]"
```

5. Show the output — specific, on-brand, ready to use
6. Ask the group: "What changed? Which elements made the biggest difference?"

---

## Hands-On Exercise

**Exercise 1:**
```
Weak prompt: "Write an email to an angry customer"

Task: Rewrite this using CRISP. Think about:
- What context does the model need?
- What role should it play?
- What exactly should it do?
- What constraints apply?
- What tone?
```

**Exercise 2:**
```
Weak prompt: "Summarise this for me"

Task: Rewrite this for YOUR specific use case — something you actually do at work.
```

Debrief: Ask 2–3 pairs to share their improved prompts. Discuss what made them stronger.

---

## Module 3 — Prompt Library Walkthrough

**Steps to demo:**
1. Navigate to `/prompt-library/customer-service/`
2. Open `complaint-triage.md`
3. Walk through the metadata, problem statement, prompt, and example
4. Show how to copy the prompt and fill in the variables
5. Show how to submit a new prompt via a Pull Request

---

## Module 4 — Responsible AI

**Key points:**
- AI output = first draft, not final answer
- Never paste customer PII into a public AI tool
- Customer-facing output always needs human review
- When in doubt, escalate — don't guess

**Quick quiz (group):**
> "I'm going to describe a situation. Tell me: safe to use AI, or needs caution?"

1. Summarising your own meeting notes — ✅ safe
2. Drafting a response to a complaint using the real customer name — ⚠️ anonymise first
3. Pasting a contract with client names for summarising in ChatGPT — ❌ not permitted
4. Using an approved library prompt to classify an anonymised ticket — ✅ safe

---

## Self-Paced Learning Path

For team members who can't attend the live session:

1. Read [`docs/quick-start.md`](quick-start.md) — 5 minutes
2. Read [`framework/crisp-framework.md`](../framework/crisp-framework.md) — 10 minutes
3. Try the hands-on exercises above on your own — 15 minutes
4. Browse [`/prompt-library/customer-service/`](../prompt-library/customer-service/) — 10 minutes
5. Read [`framework/responsible-ai.md`](../framework/responsible-ai.md) — 10 minutes
6. Write one prompt for a real task you do at work — 15 minutes

Total: ~65 minutes

---

## Capability Progression

| Level | What they can do |
|-------|-----------------|
| **AI Aware** | Understands what LLMs are; uses AI tools safely |
| **Prompt Practitioner** | Applies CRISP; writes effective prompts for daily tasks; uses the library |
| **AI Power User** | Uses advanced techniques; builds personal prompt libraries; trains others informally |
| **AI Champion** | Leads AI use in their department; enforces governance; identifies new use cases |

---

## Related

- [Quick Start](quick-start.md)
- [CRISP Framework](../framework/crisp-framework.md)
- [Responsible AI](../framework/responsible-ai.md)
- [Prompt Library](../prompt-library/)
