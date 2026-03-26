Add branch-aware filtering to a flow so users can select which ABCMI church branch they're asking about.

Arguments: `$ARGUMENTS` (optional: branch name or flow to update)

## What this command does

ABCMI has multiple branches (Main Church, Camp 8, etc.) stored in `db/branches.json`. This command adds branch selection capability to a flow or verifies it's already branch-aware.

## Steps

1. **Read current branch data** — Read `db/branches.json` to get the list of active branches and their IDs.

2. **Check if `branch_id` slot exists** in `domain/general/_shared.yml`. If not, add it as a shared `controlled` slot (set by action, not LLM, since the user picks from buttons).

3. **Create or update the target flow** in `data/` to include a branch selection step:
   ```yaml
   - action: action_list_branches
     next: select_branch
   - id: select_branch
     collect: branch_id
     description: The ID of the ABCMI branch the user selected
     utter: utter_ask_branch
   ```

4. **Create `domain/general/branch.yml`** (if not exists) with:
   - `branch_id` slot (type: text, mapping: controlled)
   - `utter_ask_branch` response with buttons for each active branch
   - `action_list_branches` declaration

5. **Create `actions/general/action_list_branches.py`**:
   - Reads `db/branches.json` via `get_branches(session_id)`
   - Builds a button response with branch names and `/SetSlots(branch_id=<id>)` payloads
   - Only shows `status: active` branches

6. **Update `actions/db.py`** — Ensure `Branch` model and `get_branches(session_id)` function exist.

7. **Report** — List all created/modified files.
