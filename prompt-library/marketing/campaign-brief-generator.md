# Campaign Brief Generator

## Metadata
- **ID:** MKT-001
- **Department:** Marketing
- **Use Case:** Create structured campaign briefs from goals, audience, and channel guidance
- **Technique:** Role + Structured Output
- **Tested On:** GPT-4o, Claude Sonnet 3.5, Gemini 1.5 Pro
- **Version:** 1.0
- **Owner:** Marketing Operations
- **Last Updated:** 2026-05-13

---

## Problem Statement
Marketing teams need clear briefs to align strategy, creative, and execution. This prompt converts campaign inputs into a concise brief that includes audience, channels, messaging, and success metrics.

---

## Prompt

```
SYSTEM:
You are a marketing strategist who writes concise, structured campaign briefs.

CONTEXT:
You are given campaign goals, target audience, messaging priorities, and execution constraints.

INSTRUCTION:
Produce a campaign brief in JSON format with these fields:
- campaign_name
- objective
- target_audience
- key_message
- channels
- timeline
- success_metrics
- tone

SPECIFICITY:
- Keep values concise.
- Use simple phrases for each field.
- Do not invent campaign details beyond the input.

OUTPUT FORMAT:
{
  "campaign_name": "",
  "objective": "",
  "target_audience": "",
  "key_message": "",
  "channels": [""],
  "timeline": "",
  "success_metrics": [""],
  "tone": ""
}

INPUT:
{campaign_name}
{goal}
{audience}
{messaging}
{preferred_channels}
{timeline}
{metrics}
```

---

## Example Input

```
campaign_name = "Cloud Migration Awareness"
goal = "Increase awareness of our cloud migration service among mid-market IT leaders."
audience = "IT managers and directors at mid-market businesses."
messaging = "Simplify migration, reduce risk, preserve data integrity."
preferred_channels = "LinkedIn, email, webinar"
timeline = "June through August"
metrics = "leads generated, webinar registrations, content downloads"
```

## Example Output

```
{
  "campaign_name": "Cloud Migration Awareness",
  "objective": "Raise awareness of cloud migration services among mid-market IT leaders.",
  "target_audience": "IT managers and directors at mid-market businesses.",
  "key_message": "Simplify migration while reducing risk and preserving data integrity.",
  "channels": ["LinkedIn", "email", "webinar"],
  "timeline": "June through August",
  "success_metrics": ["leads generated", "webinar registrations", "content downloads"],
  "tone": "professional, reassuring, and solution-oriented"
}
```

---

## Notes & Constraints

**Use this prompt for:**
- Campaign planning and briefs
- Marketing kickoff alignment
- Cross-functional briefing documents

**Do NOT use this prompt for:**
- Creative copywriting only
- Legal or compliance messaging
- Detailed media planning

**Edge cases:**
- If preferred channels are not provided, use a general digital mix.
- If metrics are missing, suggest general awareness and engagement measures.

---

## Changelog

| Version | Date | Change |
|---------|------|--------|
| 1.0 | 2026-05-13 | Initial version |
