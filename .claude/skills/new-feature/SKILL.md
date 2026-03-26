---
name: new-feature
description: Scaffold a complete Rasa CALM feature for the ABCMI church chatbot — creates the flow YAML, domain YAML, custom action Python file, seed data, and E2E test in one go.
argument-hint: "<feature-name> <domain>"
user-invocable: true
allowed-tools: Read, Write, Edit, Glob, Grep, Bash
---

# Create New ABCMI Church Chatbot Feature

Create a complete Rasa CALM feature with all required files. Arguments: `$ARGUMENTS`

If arguments are provided, parse them as `<feature-name> <domain>` (e.g., `prayer_request prayer`).
If no arguments, ask what feature to create.

## Steps

1. **Read references** — Read `CLAUDE.md` for the target structure and conventions. Read existing examples in the project to match patterns:
   - A flow file from `data/`
   - Its corresponding domain file from `domain/`
   - Its corresponding action file from `actions/`

2. **Create the flow file** at `data/<domain>/<feature_name>.yml`:
   - Include `flows:` root key
   - Add descriptive `name:` and `description:`
   - Define `steps:` with `collect`, `action`, and branching logic
   - Use `confirmation` collect step with `ask_before_filling: true` for submission flows

3. **Create the domain file** at `domain/<domain>/<feature_name>.yml`:
   - Start with `version: "3.1"`
   - Define feature-specific slots with proper `type:` and `mappings:`
   - Declare custom actions under `actions:`
   - Write all `responses:` referenced by the flow (including `utter_ask_<slot>` for each collected slot)
   - Add `metadata: rephrase: True` to conversational responses

4. **Create the action file** at `actions/<domain>/<action_name>.py`:
   - Follow the standard Action class template
   - Import from `actions.db`
   - Use `tracker.sender_id` for DB access
   - Return `SlotSet` events

5. **Ensure `__init__.py`** exists in `actions/<domain>/`

6. **Create seed data** in `db/<data_file>.json` if needed (for readable entities) or ensure the collection file exists (for writable entities like submissions).

7. **Update `actions/db.py`** — Add the Pydantic model and CRUD functions for the new entity if they don't exist yet.

8. **Create E2E test** at `tests/e2e_test_cases/without_stub/<domain>/<feature_name>.yml` with at least one happy-path test case.

9. **Report** — List all created/modified files and summarize the feature.
