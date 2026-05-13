# Model Benchmarking Guide

Use this guide when you need to choose between models for a specific prompt, or when evaluating whether a prompt performs better on one model than another.

---

## When to Benchmark

- You're deploying a new prompt and haven't decided which model to use
- A prompt is underperforming and you suspect a model change might help
- A major model update has been released and you want to verify behaviour hasn't degraded
- You're comparing cost vs performance tradeoffs for a high-volume prompt

---

## Benchmarking Dimensions

Score each model from 1–5 on each dimension for your specific prompt:

| Dimension | What to measure |
|-----------|----------------|
| **Accuracy** | Does the output contain correct, grounded information? |
| **Format adherence** | Does the output match the specified format every time? |
| **Consistency** | Is the output stable across 5 runs on the same input? |
| **Instruction following** | Does the model follow all constraints (length, tone, structure)? |
| **Edge case handling** | Does the model degrade gracefully on unusual inputs? |
| **Latency** | How long does the model take to respond? (relevant for real-time use cases) |
| **Cost** | Cost per 1K tokens — relevant for high-volume prompts |

---

## Benchmarking Template

```
Prompt ID:     [ID]
Benchmarker:   [Name]
Date:          [Date]
Test inputs:   [Number of inputs used]

                    GPT-4o    Claude Sonnet    Gemini 1.5 Pro
─────────────────────────────────────────────────────────────
Accuracy             /5           /5                /5
Format adherence     /5           /5                /5
Consistency          /5           /5                /5
Instruction follow   /5           /5                /5
Edge case handling   /5           /5                /5
Latency (avg ms)     ___          ___               ___
Cost / 1K tokens     ___          ___               ___
─────────────────────────────────────────────────────────────
TOTAL               /25          /25               /25

Recommended model: ___________
Reason: ___________
```

---

## Reference: Model Characteristics by Task Type

| Task type | Recommended starting point | Why |
|-----------|---------------------------|-----|
| Complex reasoning / triage | Claude Sonnet | Best instruction adherence; transparent reasoning |
| Classification / routing | GPT-4o or Claude | Both strong; test both |
| Long document Q&A | Claude (200K context) or Gemini (1M context) | Larger context window |
| JSON / structured output | GPT-4o (native JSON mode) | Most reliable schema adherence |
| Google Workspace integration | Gemini | Native integration |
| Code generation | GPT-4o | Strongest at code tasks |
| Customer-facing tone | Claude | Most careful with sensitive topics |

---

## Versioning After Benchmarking

If benchmarking leads you to change the target model for a prompt:
1. Update the `Tested On` field in the prompt metadata
2. Version-bump the prompt (e.g. 1.0 → 1.1)
3. Document the change in the prompt's Changelog
4. Re-run the testing checklist on the new model

---

## Related

- [Model Comparison](../framework/model-comparison.md)
- [Testing Checklist](testing-checklist.md)
- [Versioning Guidelines](../guidelines/versioning.md)
