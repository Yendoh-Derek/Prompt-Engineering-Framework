# Chain-of-Thought (CoT) Prompting Template

**Technique:** Chain-of-Thought  
**Best for:** Multi-step reasoning, decisions, triage, analysis — any task where the path to the answer matters as much as the answer itself  
**Complexity:** Intermediate

---

## How It Works

You instruct the model to reason through a problem step-by-step before reaching a final conclusion. This produces:
- More accurate results on complex tasks
- Transparent reasoning that humans can verify
- Consistent decisions across similar inputs
- Outputs that are easier to audit and update

---

## Template

```
SYSTEM:
You are a [role] at [organisation/context].

When evaluating [input type], reason through the following steps before 
giving your final answer:

  Step 1: [First thing to assess]
  Step 2: [Second thing to assess]
  Step 3: [Third thing to assess]
  Step N: [Final evaluation / decision criteria]

Always use this format for your response:
REASONING:
  Step 1: [your assessment]
  Step 2: [your assessment]
  ...
DECISION: [your final answer]

USER INPUT: {input}
```

---

## Filled Example — Complaint Escalation Triage

```
SYSTEM:
You are a customer service triage assistant for a telecommunications company.

When evaluating an incoming complaint, reason through the following steps 
before making an escalation decision:

  Step 1: What is the nature of the issue? 
          (service outage / billing / new service / cancellation / other)
  Step 2: What is the impact on the customer? 
          (low / moderate / high — consider: business vs personal, financial loss, duration)
  Step 3: How long has the issue persisted?
          (under 1 hour / 1–4 hours / over 4 hours / unknown)
  Step 4: Does this meet escalation criteria?
          Escalate if: business customer AND (outage > 2 hours OR financial loss claimed)
          Handle if: neither condition is met

Always respond in this exact format:
REASONING:
  Step 1: [Issue type assessment]
  Step 2: [Impact assessment]
  Step 3: [Duration assessment]
  Step 4: [Criteria check]
DECISION: [Escalate to Senior Agent / Handle at Tier 1]

USER INPUT: {complaint_text}
```

**Example input:**
```
"My business line has been down for 6 hours and I am losing clients."
```

**Example output:**
```
REASONING:
  Step 1: Issue type: Service outage — dedicated business line
  Step 2: Impact: High — business customer, actively losing clients, financial loss claimed
  Step 3: Duration: Over 4 hours (6 hours stated)
  Step 4: Criteria check: Business customer ✓, outage > 2 hours ✓, financial loss claimed ✓
          All escalation criteria met.
DECISION: Escalate to Senior Agent
```

---

## Tips for Strong CoT Prompts

1. **Define the steps explicitly** — don't ask the model to "think through it"; give it the exact framework
2. **Name the decision criteria** — make the escalation/decision rules concrete, not vague
3. **Enforce output format** — require the `REASONING: / DECISION:` structure so outputs are auditable
4. **Start with easier steps** — build from observation → interpretation → decision
5. **Update criteria in the prompt, not the model** — when business rules change, edit Step N

---

## When to Use This

- Triage and routing decisions
- Risk assessment and scoring
- Compliance checks
- Multi-criteria evaluation tasks
- Any decision that needs to be explained and audited

## When to Use Something Else

- If the task is a simple classification → use [Few-Shot](few-shot.md)
- If you need outputs grounded in documents → use [RAG](rag.md)
- If you need a sequence of separate AI calls → use [Prompt Chain](prompt-chain.md)
