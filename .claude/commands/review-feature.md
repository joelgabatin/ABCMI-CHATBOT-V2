Review a Rasa CALM feature for consistency — checks flow, domain, action, and seed data all align.

Arguments: `$ARGUMENTS` (required: feature name or domain, e.g. "prayer_request" or "counseling")

## What this command does

Performs a deep consistency check on a single feature's complete stack: flow YAML, domain YAML, action Python file, and seed data.

## Steps

1. **Locate files** for the given feature:
   - Flow: `data/<domain>/<feature>.yml`
   - Domain: `domain/<domain>/<feature>.yml`
   - Action(s): `actions/<domain>/<action>.py`
   - Seed data: `db/<entity>.json`

2. **Cross-reference checks**:

   a. **Slots** — Every `collect:` in the flow has a matching slot in the domain. No flow slot is missing from domain.

   b. **Actions** — Every `action:` step in the flow is declared in the domain's `actions:` list AND has a Python class whose `name()` returns that action ID.

   c. **Responses** — Every `utter:` in the flow has a matching response in the domain. Every `utter_ask_<slot>` response exists for each collected slot.

   d. **DB imports** — Every function imported in the action file exists in `actions/db.py`.

   e. **Slot mappings** — User-provided slots use `from_llm`. Action-set slots use `controlled`.

   f. **Confirmation pattern** — If the flow collects `confirmation`, verify `ask_before_filling: true` is set on that step.

   g. **Return value** — If the action sets `return_value`, verify the flow has branching logic on `slots.return_value`.

3. **Check against CSV schema** — If the feature reads from a CSV-sourced JSON file, verify the Pydantic model fields match the CSV columns (use `db/*_rows.csv` as reference).

4. **Report** — List all issues found (FAIL) and all passing checks (PASS). Suggest fixes for each failure.
