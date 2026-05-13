# Agentic Workflow Template

**Technique:** Agentic Workflow / Tool-Use Prompting  
**Best for:** Tasks where the AI needs to take actions, use external tools, or make sequential decisions autonomously  
**Complexity:** Advanced

---

## How It Works

An AI agent is given a goal, a set of tools it can call, and instructions for how to decide between them. It reasons about what to do next, calls a tool, observes the result, and continues until the task is complete — with human checkpoints where needed.

---

## Core Agent System Prompt Template

```
SYSTEM:
You are an autonomous agent for [organisation/team].
Your goal is to [high-level objective].

You have access to the following tools:
- [tool_name_1]: [what it does, when to use it]
- [tool_name_2]: [what it does, when to use it]
- [tool_name_3]: [what it does, when to use it]

OPERATING RULES:
1. Think step-by-step before calling any tool
2. Call only one tool at a time
3. After each tool result, reassess whether the goal is complete
4. If you are uncertain about an action, STOP and ask for human clarification
5. Never take irreversible actions (send, delete, submit) without human approval

HUMAN CHECKPOINT:
Before [sending / submitting / deleting], always output:
"CHECKPOINT: I am about to [action]. Please confirm: YES / NO"
Wait for confirmation before proceeding.

TASK: {task_description}
```

---

## Filled Example — Automated Ticket Resolution Agent

```
SYSTEM:
You are a customer service automation agent for a telecoms company.
Your goal is to process incoming customer complaints end-to-end, from 
classification through to drafting a resolution, with human approval 
before any customer-facing message is sent.

You have access to the following tools:
- search_knowledge_base(query): Search internal policy and product documentation
- classify_complaint(text): Returns structured classification JSON
- get_customer_account(account_id): Retrieve customer account details (anonymised)
- draft_response(context, classification): Draft a customer-facing response
- create_crm_ticket(data): Log a ticket in the CRM system
- send_to_human_review(draft, context): Queue for agent review before sending

OPERATING RULES:
1. Always classify the complaint before drafting a response
2. Always search the knowledge base before drafting — ground the response in policy
3. Never send a response to the customer directly — always route through send_to_human_review
4. If the complaint involves a potential legal claim, stop and flag immediately
5. Log every action in the CRM ticket

HUMAN CHECKPOINT:
After drafting a response, output:
"CHECKPOINT: Draft response ready for review. Routing to human agent."
Then call send_to_human_review().

INCOMING COMPLAINT: {complaint_text}
ACCOUNT ID: {account_id}
```

---

## Agent Decision Loop (Pseudocode)

```python
def agent_loop(task, tools, max_steps=10):
    history = [{"role": "user", "content": task}]
    
    for step in range(max_steps):
        response = call_llm(system_prompt, history)
        
        if response.tool_call:
            tool_name = response.tool_call.name
            tool_args = response.tool_call.arguments
            
            # Human checkpoint before irreversible actions
            if tool_name in IRREVERSIBLE_TOOLS:
                confirmed = request_human_approval(tool_name, tool_args)
                if not confirmed:
                    break
            
            result = tools[tool_name](**tool_args)
            history.append({"role": "tool", "content": result})
        
        elif response.final_answer:
            return response.final_answer
        
        else:
            # Model is reasoning — continue
            history.append({"role": "assistant", "content": response.text})
    
    return "Max steps reached — human review required"
```

---

## Safety Checklist for Agentic Prompts

Before deploying an agent, verify:

- [ ] All irreversible actions (send, delete, submit, post) require human confirmation
- [ ] The agent has a maximum step limit to prevent infinite loops
- [ ] The agent knows when to stop and ask for help
- [ ] Tool access is scoped to only what the agent needs
- [ ] All actions are logged for audit
- [ ] There is a clear escalation path for unexpected situations

---

## When to Use This

- End-to-end workflow automation with multiple tools
- Tasks that require dynamic decision-making (the next step depends on the previous result)
- Integrations with external services via MCP or function calling

## When to Use Something Else

- If the steps are fixed and sequential → use [Prompt Chain](prompt-chain.md)
- If the task is single-step → use any foundational template
- If your team isn't ready for autonomous AI actions → start with prompt chains and add human checkpoints at every step
