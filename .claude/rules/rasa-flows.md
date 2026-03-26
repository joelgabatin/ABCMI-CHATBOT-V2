---
paths:
  - "data/**/*.yml"
---

# Rasa CALM Flow Rules

When creating or editing flow YAML files in `data/`:

1. Flow files do NOT have a `version:` key — they start with `flows:`
2. Every flow MUST have `name:` and `description:` — the LLM uses the description for intent routing
3. Every `collect:` step SHOULD have a `description:` to help the LLM extract the right value
4. Use `ask_before_filling: true` on confirmation collect steps to always prompt the user
5. Sub-flows callable only via `call:` must have `if: False` to prevent direct triggering
6. Terminal branches must end with `next: END`
7. Use `set_slots:` with `null` values to clear slots when retrying a step
8. Use `rejections:` on collect steps for input validation before acceptance
9. Slot references in conditions: `slots.<slot_name>` (e.g., `slots.confirmation`)
10. Never use `intent:` triggers in CALM flows — flows are triggered by the LLM based on descriptions
11. Only system patterns (in `data/system/patterns/`) use `nlu_trigger:` with `intent:`
12. Use `call:` for sub-flow invocation, `action:` for custom action execution — they are different
13. Keep flow descriptions specific enough that the LLM can distinguish between similar flows
