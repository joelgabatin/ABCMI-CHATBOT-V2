---
paths:
  - "domain/**/*.yml"
---

# Rasa Domain YAML Rules

When creating or editing domain YAML files in `domain/`:

1. Always start with `version: "3.1"`
2. Slot mapping types:
   - `from_llm` — user-provided data extracted by the LLM
   - `controlled` — only set by custom actions or `set_slots` in flows
3. Categorical slots MUST define `values:` list
4. Response naming conventions:
   - `utter_<descriptive_name>` — bot messages
   - `utter_ask_<slot_name>` — auto-matched when a flow collects that slot
5. Button payloads use `/SetSlots(slot_name=value)` format
6. Add `metadata: rephrase: True` to responses that should be contextually reworded by the NLG rephraser
7. Never redefine shared slots from `domain/general/_shared.yml` (confirmation, date, time, full_name, email, phone, return_value, church_name, agent_name)
8. Every custom action used in any flow MUST be declared under `actions:` in the corresponding domain file
9. Multiple response variations can be listed under the same response key — Rasa picks randomly
10. Slot `initial_value:` is only for static configuration slots (like church_name), not for user-provided data
