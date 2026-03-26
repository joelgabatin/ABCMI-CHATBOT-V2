---
paths:
  - "actions/db.py"
  - "db/**/*.json"
---

# Database Layer Rules

When working with `actions/db.py` or `db/*.json` seed data:

1. All data models use Pydantic `BaseModel`
2. JSON files in `db/` are seed data — copied per-session to temp directories on first access
3. Never modify `db/` JSON files at runtime — always use the session-scoped copy via `read_db()`/`write_db()`
4. Function naming: `get_<entity>()`, `add_<entity>()`, `write_<entity>()`
5. All DB functions take `session_id` as the first parameter
6. Read-only collections return `List[Model]`, singletons return `Model`
7. Writable collections (prayer_requests, feedback, etc.) start as empty `[]` in seed data
8. Dates use ISO format in JSON: `"2025-01-15T09:00:00"`
9. Use `rasa.shared.utils.io.read_json_file` and `rasa.nlu.utils.write_json_to_file` for file I/O
10. The project name in `get_session_db_path` should be `"abcmi-church-agent"`
11. Keep models minimal — only fields that are actually used by actions
