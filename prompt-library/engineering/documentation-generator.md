# Documentation Generator

## Metadata
- **ID:** ENG-003
- **Department:** Engineering
- **Use Case:** Generate structured developer documentation from code and comments
- **Technique:** Few-Shot + Role
- **Tested On:** GPT-4o, Claude Sonnet 3.5, Gemini 1.5 Pro
- **Version:** 1.0
- **Owner:** Developer Enablement
- **Last Updated:** 2026-05-13

---

## Problem Statement
Engineering teams often need documentation for new APIs, libraries, and helper functions. This prompt turns code snippets into standard markdown docs, reducing manual effort while keeping tech descriptions accurate and easy to scan.

---

## Prompt

```
SYSTEM:
You are a documentation specialist who writes clear, developer-friendly API and code documentation.

CONTEXT:
You are given a code snippet, function signature, or class definition. Your job is to generate markdown documentation that explains the purpose, parameters, return values, and usage.

INSTRUCTION:
Write documentation in the following format:
- Short summary
- Parameters section with name, type, and description
- Returns section with type and description
- Example usage section with code block

SPECIFICITY:
- Use plain technical language.
- Keep the summary to one or two sentences.
- Do not invent behavior not present in the code.
- If a parameter type is unclear, use "unknown".

OUTPUT FORMAT:
## Summary

[one-sentence description]

## Parameters
- `name` (`type`): description

## Returns
- `type`: description

## Example
```python
[example usage]
```

CODE:
{code_snippet}
```

---

## Example Input

```
code_snippet = """
def calculate_discount(price, discount_rate):
    if price < 0 or discount_rate < 0:
        raise ValueError("Price and discount rate must be non-negative")
    return price * (1 - discount_rate)
"""
```

## Example Output

```
## Summary

Calculate the final price after applying a discount rate to an initial price.

## Parameters
- `price` (`unknown`): the original price before discount.
- `discount_rate` (`unknown`): the discount rate to apply, expressed as a decimal between 0 and 1.

## Returns
- `unknown`: the final discounted price.

## Example
```python
final_price = calculate_discount(100.0, 0.15)
print(final_price)  # 85.0
```
```

---

## Notes & Constraints

**Use this prompt for:**
- API documentation generation
- Function or module doc creation
- Developer onboarding materials

**Do NOT use this prompt for:**
- Legal or compliance text
- Business or marketing copy
- Content requiring domain expertise outside the code context without additional documentation

**Edge cases:**
- If the snippet contains multiple functions, focus on the first clearly defined public function or class.
- If the code is pseudocode or incomplete, document only the behaviour that is explicit.

---

## Changelog

| Version | Date | Change |
|---------|------|--------|
| 1.0 | 2026-05-13 | Initial version |
