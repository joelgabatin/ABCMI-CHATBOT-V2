Convert CSV seed files in db/ to JSON files for the chatbot database layer.

## What this command does

Reads all `*_rows.csv` files in the `db/` directory and converts them into properly structured JSON seed files that the `actions/db.py` layer can read.

## CSV → JSON Mapping

| CSV File | JSON Output | Notes |
|----------|-------------|-------|
| `branches_rows.csv` | `db/branches.json` | Array of branch objects |
| `pastors_rows.csv` | `db/pastors.json` | Array of pastor objects |
| `regions_rows.csv` | `db/regions.json` | Array of region objects |
| `ministries_rows.csv` | `db/ministries.json` | Array of ministry objects (parse JSON arrays in `activities` column) |
| `ministry_events_rows.csv` | `db/ministry_events.json` | Array of event objects |
| `service_schedules_rows.csv` | `db/service_schedules.json` | Array of schedule objects |
| `bible_study_groups_rows.csv` | `db/bible_study_groups.json` | Array of group objects (parse JSON arrays in `activities` column) |
| `bible_study_requests_rows.csv` | `db/bible_study_requests.json` | Array of request objects (starts populated) |
| `counseling_requests_rows.csv` | `db/counseling_requests.json` | Array of requests (starts populated for demo) |
| `daily_devotions_rows.csv` | `db/daily_devotions.json` | Array of devotional objects |
| `testimonies_rows.csv` | `db/testimonies.json` | Array of testimony objects |
| `church_beliefs_rows.csv` | `db/church_beliefs.json` | Array sorted by `sort_order` |
| `church_history_rows.csv` | `db/church_history.json` | Array sorted by `sort_order` |
| `church_vmd_rows.csv` | `db/church_vmd.json` | Single object (take row id=1) |

## Steps

1. Read all CSV files in `db/` matching the pattern `*_rows.csv`
2. For each CSV, parse the header row to determine fields
3. Convert each data row to a JSON object — handle these special cases:
   - **JSON string columns** (e.g., `activities` in ministries): parse the JSON string into a real array
   - **Boolean columns** (`is_member`, `anonymous`, `visible`, `featured`, `published`): convert "true"/"false" strings to JSON booleans
   - **Integer columns** (`id`, `member_count`, `members`, `max_members`, `likes`, `sort_order`, `branch_id`, `region_id`): convert to integers
   - **Timestamps** (`created_at`, `updated_at`): keep as-is (ISO strings)
   - **Empty strings**: convert to `null`
4. Write the output JSON file (array of objects, or single object for `church_vmd`)
5. Strip the `- DB` / `- DB asdf` test suffixes from any text values (these are dev artifacts)
6. Report a summary of all converted files and record counts
