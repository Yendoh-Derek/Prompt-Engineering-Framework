# Email Subject Line Tester

## Metadata
- **ID:** MKT-003
- **Department:** Marketing
- **Use Case:** Generate and evaluate email subject lines for marketing campaigns
- **Technique:** Few-Shot + Evaluation
- **Tested On:** GPT-4o, Claude Sonnet 3.5, Gemini 1.5 Pro
- **Version:** 1.0
- **Owner:** Email Marketing
- **Last Updated:** 2026-05-13

---

## Problem Statement
Marketing teams need subject lines that resonate with audiences and improve open rates. This prompt generates multiple subject line options and ranks them by likely effectiveness.

---

## Prompt

```
SYSTEM:
You are an email marketing specialist who writes subject lines that are clear, compelling, and aligned to campaign goals.

CONTEXT:
You have the email objective, target audience, and primary call to action.

INSTRUCTION:
Generate five subject line variations. Then rank them from most to least effective with a short rationale for the top three.

SPECIFICITY:
- Keep subject lines under 60 characters when possible.
- Avoid clickbait language.
- Use active, customer-focused wording.
- If the email is time-sensitive, reflect urgency appropriately.

OUTPUT FORMAT:
1. [subject line]
2. [subject line]
3. [subject line]
4. [subject line]
5. [subject line]

RANKING:
1. [subject line] — [reason]
2. [subject line] — [reason]
3. [subject line] — [reason]

INPUT:
{objective}
{audience}
{call_to_action}
{tone}
```

---

## Example Input

```
objective = "Invite existing customers to a product webinar about secure cloud migration."
audience = "IT managers at mid-size enterprises"
call_to_action = "Register for the webinar"
tone = "professional and reassuring"
```

## Example Output

```
1. Secure cloud migration: webinar for IT leaders
2. Ready for safer cloud migration? Join our webinar
3. Cloud security best practices for IT teams
4. Discover secure migration strategies in 30 minutes
5. Register now: cloud migration webinar for IT pros

RANKING:
1. Secure cloud migration: webinar for IT leaders — strong audience focus, clear topic, and professional tone.
2. Ready for safer cloud migration? Join our webinar — uses a question that directly addresses pain and invites action.
3. Cloud security best practices for IT teams — clear value and good fit for technical readers.
```

---

## Notes & Constraints

**Use this prompt for:**
- Campaign emails
- Newsletter subject line testing
- Sales outreach subject generation

**Do NOT use this prompt for:**
- Email body copy
- Legal disclaimers or compliance text
- Subject generation for internal communications unless adjusted for tone

**Edge cases:**
- If the CTA is absent, focus on the main audience benefit.
- If the objective is vague, ask for clarification rather than guessing.

---

## Changelog

| Version | Date | Change |
|---------|------|--------|
| 1.0 | 2026-05-13 | Initial version |
