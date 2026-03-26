---
name: csv-import
description: Convert CSV seed files in db/ to JSON files for the chatbot database layer. Reads *_rows.csv exports and outputs clean JSON.
argument-hint: "[csv-filename or 'all']"
user-invocable: true
allowed-tools: Read, Write, Bash, Glob
---

# Convert CSV Seed Data to JSON

Convert ABCMI church database CSV exports to JSON seed files. Arguments: `$ARGUMENTS`

Parse the argument:
- If `all` or no argument → convert every `*_rows.csv` file in `db/`
- If a specific filename (e.g. `ministries`) → convert only `db/ministries_rows.csv`

## Conversion Steps

1. **Identify files to convert** — Glob `db/*_rows.csv` for all or filter by argument.

2. **For each CSV file**, write and run a Python conversion script using the `csv-importer` agent rules:

```python
import csv, json, re

def clean_text(val):
    return re.sub(r'\s*-\s*DB(\s+asdf)?$|\s+adsf$|\s+asdf$', '', str(val)).strip() if val else None

def coerce(key, val):
    if val == '': return None
    int_cols = {'id','member_count','members','max_members','likes','sort_order',
                'branch_id','region_id','branch_ministry_id','group_id','joined_year','established'}
    bool_cols = {'is_member','anonymous','visible','featured','published'}
    json_cols = {'activities'}
    if key in int_cols:
        try: return int(val)
        except: return val
    if key in bool_cols:
        return val.lower() == 'true'
    if key in json_cols:
        try: return json.loads(val)
        except: return val
    return clean_text(val)

csv_path = 'db/<entity>_rows.csv'
json_path = 'db/<entity>.json'
rows = []
with open(csv_path, newline='', encoding='utf-8') as f:
    for row in csv.DictReader(f):
        rows.append({k: coerce(k, v) for k, v in row.items()})
# For church_vmd: use rows[0] (singleton)
# For church_beliefs/history: sort by sort_order
with open(json_path, 'w', encoding='utf-8') as f:
    json.dump(rows, f, indent=2, ensure_ascii=False)
```

3. **Special handling**:
   - `church_vmd_rows.csv` → write `rows[0]` (single object, not array)
   - `church_beliefs_rows.csv` → sort by `sort_order` before writing
   - `church_history_rows.csv` → sort by `sort_order` before writing

4. **Report** — Show file name, record count, and any parse warnings for each converted file.
