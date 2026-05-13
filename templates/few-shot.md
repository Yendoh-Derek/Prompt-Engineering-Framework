# Few-Shot Prompting Template

**Technique:** Few-Shot Learning  
**Best for:** Classification, routing, formatting, labelling — any task where the model needs to learn a consistent pattern  
**Complexity:** Foundational

---

## How It Works

You provide 2–5 labelled examples of input → output pairs before the actual query. The model infers the pattern from your examples and applies it consistently — no retraining required.

**Rule of thumb:** More varied examples = better generalisation. Cover the main categories your inputs will fall into.

---

## Template

```
SYSTEM:
[Role and context. Describe the task and what the output categories/formats are.]

INSTRUCTION:
[Classify / Label / Format / Extract] the following input.
[Output format specification — e.g. "Respond with the category only."]

--- EXAMPLES ---

Input: [Example 1 input]
Output: [Example 1 output]

Input: [Example 2 input]
Output: [Example 2 output]

Input: [Example 3 input]
Output: [Example 3 output]

[Add 1–2 more examples if you have edge cases to cover]

--- END EXAMPLES ---

Input: {user_input}
Output:
```

---

## Filled Example — Email Intent Classification

```
SYSTEM:
You are an email routing assistant for a customer service team.
Classify incoming customer emails into one of the following categories:
[BILLING | TECHNICAL | NEW_SERVICE | CANCELLATION | COMPLAINT | OTHER]
Respond with the category name only. No explanation needed.

--- EXAMPLES ---

Input: "I'd like to add a second SIM card to my business plan."
Output: NEW_SERVICE

Input: "My internet has been down for three days and no one has helped me."
Output: TECHNICAL

Input: "I was charged for a service I cancelled two months ago."
Output: BILLING

Input: "I am extremely unhappy with the level of service I have received.
I want to escalate this to a manager."
Output: COMPLAINT

Input: "I would like to cancel my contract at the end of this month."
Output: CANCELLATION

--- END EXAMPLES ---

Input: {email_body}
Output:
```

---

## Tips for Strong Few-Shot Prompts

1. **Cover all categories** — include at least one example per output class
2. **Use realistic examples** — edge cases and ambiguous inputs are especially valuable
3. **Keep examples consistent in format** — the model mirrors your formatting
4. **Order matters slightly** — the last 1–2 examples have the most influence; put your clearest examples last
5. **Test with tricky inputs** — examples near the boundary between categories

---

## When to Use This

- Classifying inputs (emails, tickets, documents)
- Routing to departments or workflows
- Extracting structured data from unstructured text
- Standardising output format across varied inputs

## When to Use Something Else

- If the task requires step-by-step reasoning → use [Chain-of-Thought](chain-of-thought.md)
- If you need outputs grounded in your documents → use [RAG](rag.md)
- If you need structured JSON output → use [Structured Output](structured-output.md)
