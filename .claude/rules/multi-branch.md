---
paths:
  - "data/**/*.yml"
  - "domain/**/*.yml"
  - "actions/**/*.py"
---

# Multi-Branch Support Rules

ABCMI has multiple church branches (e.g. Main Church in Baguio City, Camp 8 Branch) stored in `db/branches.json`. Flows that show branch-specific data must be branch-aware.

## Branch Data Structure

```json
{
  "id": 1,
  "name": "ABCMI Main Church",
  "location": "East Quirino Hill, Baguio City",
  "status": "active",
  "member_count": 245,
  "region_id": 1
}
```

## When to Be Branch-Aware

The following data types are branch-specific and must filter by branch:
- **Service schedules** — `service_schedules.json` has `branch_id`
- **Pastors/leaders** — `pastors.json` has `branch_id`
- **Ministry events** — `ministry_events.json` has `branch_ministry_id`
- **Bible study groups** — `bible_study_groups.json` has `branch` name field

The following are church-wide (not branch-specific):
- VMD, beliefs, history — shared across all branches
- Testimonies — show all, mention branch in display
- Daily devotions — shared content

## Branch Selection Pattern in Flows

When a flow needs branch-specific data, add a branch selection step:

```yaml
- action: action_list_branches
  next: select_branch
- id: select_branch
  collect: branch_id
  description: The ABCMI branch the user wants information about
  utter: utter_ask_branch
  ask_before_filling: true
```

## Branch Slot

- Slot name: `branch_id` (type: text, mapping: controlled)
- Defined in: `domain/general/_shared.yml`
- Set by: buttons from `action_list_branches` using `/SetSlots(branch_id=<id>)` payloads

## Action Pattern for Branch-Filtered Data

```python
branch_id = tracker.get_slot("branch_id")
schedules = get_service_schedules(tracker.sender_id)
if branch_id:
    schedules = [s for s in schedules if str(s.branch_id) == str(branch_id)]
```

## Branch Response Pattern

When displaying branch info, always show the branch name and location:
```python
branches = get_branches(tracker.sender_id)
branch = next((b for b in branches if str(b.id) == str(branch_id)), None)
branch_label = f"{branch.name} — {branch.location}" if branch else "All Branches"
```

## Only Show Active Branches

Always filter branches by `status == "active"` before presenting to users.

## No Branch Slot Required for Simple Queries

If a flow shows all branches (e.g., "Where are your church locations?"), skip the collection step and display all active branches in a single response without requiring selection.
