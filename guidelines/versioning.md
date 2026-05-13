# Prompt Versioning Guidelines

Prompts are living documents. Models change, contexts shift, and better approaches emerge. Versioning keeps the library trustworthy over time.

---

## Version Format

Use semantic versioning: `MAJOR.MINOR`

| Version type | When to use | Example |
|-------------|-------------|---------|
| **MAJOR** (x.0) | Prompt logic, structure, or intent significantly changed | 1.0 → 2.0 |
| **MINOR** (x.1) | Small wording improvements, added examples, constraint tweaks | 1.0 → 1.1 |

---

## When to Version-Bump

**Always create a new version when:**
- The system prompt text changes in any meaningful way
- The target model changes (e.g. moved from GPT-3.5 to GPT-4o)
- The use case or department scope changes
- The output format changes
- A bug or failure mode is fixed

**You do not need to version-bump for:**
- Typo corrections in documentation (not the prompt itself)
- Updates to metadata fields (owner, last updated date)
- Adding a new example input/output without changing the prompt

---

## How to Document a Version Change

Update the `Changelog` table at the bottom of the prompt file:

```markdown
## Changelog
| Version | Date | Change |
|---------|------|--------|
| 1.1 | 2026-06-01 | Tightened length constraint from 150 to 100 words |
| 1.0 | 2026-05-12 | Initial version |
```

Always add new versions at the top of the table so the most recent change is visible first.

---

## Archiving Deprecated Prompts

When a prompt is fully replaced:
1. Add `[DEPRECATED]` to the filename: `complaint-triage-v1-deprecated.md`
2. Add a note at the top of the file pointing to the replacement
3. Keep the file in the library for 90 days before deletion — prompts in active use may depend on it

---

## Model Update Protocol

When a major model version is released (e.g. GPT-5, Claude 4):
1. Re-run all active prompts through the [testing checklist](../evaluation/testing-checklist.md)
2. Flag any prompts whose outputs degrade significantly
3. Update the `Tested On` field and version-bump where changes are needed
4. Post a summary in the repo's GitHub Discussions or Changelog

---

## Related

- [Testing Checklist](../evaluation/testing-checklist.md)
- [Contributing](../CONTRIBUTING.md)
- [Changelog](../CHANGELOG.md)
