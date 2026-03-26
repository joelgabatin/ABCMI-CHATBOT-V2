---
paths:
  - "actions/**/*.py"
---

# Rasa Custom Action Python Rules

When creating or editing custom action files in `actions/`:

1. Every action class extends `rasa_sdk.Action`
2. `name()` returns the snake_case action ID that matches the domain `actions:` declaration
3. `run()` signature is always: `(self, dispatcher, tracker, domain) -> List[Dict[str, Any]]`
4. Use `tracker.sender_id` for all session-scoped database operations
5. Use `tracker.get_slot("slot_name")` to read slot values — never access slots any other way
6. Return a list of `SlotSet` events: `[SlotSet("key", value)]`
7. Use `SlotSet("return_value", "success"|"error"|"not_found"|"already_exists")` for status results
8. Import database functions from `actions.db` — never read JSON files directly
9. One action per file, one responsibility per action
10. Handle `None` slot values gracefully — check before using
11. Every `actions/<domain>/` subdirectory must have an `__init__.py`
12. Never use `dispatcher.utter_message()` for responses defined in domain — let the flow handle it via `utter:` steps
13. Only use `dispatcher.utter_message()` for dynamic messages that can't be templated (rare)
14. Class names are PascalCase versions of the action name (e.g., `submit_prayer_request` -> `SubmitPrayerRequest`)
