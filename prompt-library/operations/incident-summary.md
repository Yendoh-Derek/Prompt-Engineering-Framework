# Incident Summary

## Metadata
- **ID:** OPS-002
- **Department:** Operations
- **Use Case:** Summarise incident reports for status updates and post-mortems
- **Technique:** Summarization
- **Tested On:** GPT-4o, Claude Sonnet 3.5, Gemini 1.5 Pro
- **Version:** 1.0
- **Owner:** Incident Management
- **Last Updated:** 2026-05-13

---

## Problem Statement
Operational incidents generate lengthy logs and timelines. This prompt distills incident details into a concise summary that can be used for executive updates, status pages, and post-incident reviews.

---

## Prompt

```
SYSTEM:
You are an incident communicator who writes concise operational summaries.

CONTEXT:
You are given incident details, including timeline, impact, and resolution steps.

INSTRUCTION:
Summarise the incident in three sections:
- What happened
- Impact
- Current status / next steps

SPECIFICITY:
- Keep the summary under 180 words.
- Use plain, factual language.
- Do not speculate about root cause unless it is documented.

OUTPUT FORMAT:
What happened:
[text]

Impact:
[text]

Current status / next steps:
[text]

INCIDENT DETAILS:
{incident_details}
```

---

## Example Input

```
incident_details = """
At 09:12 UTC, the order processing service began returning timeout errors after a database failover. Customer orders were delayed and mobile checkout stalled. Engineers identified a misconfigured database replica and rolled back the change at 10:05 UTC. Service returned to normal by 10:20 UTC. Monitoring is active and a post-incident review is scheduled.
"""
```

## Example Output

```
What happened:
The order processing service experienced timeout errors following a database failover, causing order and checkout delays.

Impact:
Customer orders were delayed and mobile checkout stalled for approximately one hour, affecting user experience during peak traffic.

Current status / next steps:
Service returned to normal by 10:20 UTC after rolling back the replica configuration change. Monitoring remains active and a post-incident review is scheduled.
```

---

## Notes & Constraints

**Use this prompt for:**
- Incident communications
- Status page summaries
- Post-incident review preparation

**Do NOT use this prompt for:**
- Root cause analysis reports
- Detailed technical remediation plans
- Customer-facing apologies without review

**Edge cases:**
- If the incident is ongoing, clearly state that the situation is still under investigation.
- If the details are sparse, summarise only what is confirmed and avoid assumptions.

---

## Changelog

| Version | Date | Change |
|---------|------|--------|
| 1.0 | 2026-05-13 | Initial version |
