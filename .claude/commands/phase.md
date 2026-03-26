Execute a specific build phase from the ABCMI chatbot development roadmap in CLAUDE.md.

Arguments: `$ARGUMENTS` (required: phase number, e.g. "2" or "4a")

## What this command does

The CLAUDE.md file defines 7 build phases. This command reads the target phase and executes all its steps in order.

## Steps

1. **Parse the argument** — Identify which phase to run:
   - `1` — Scaffold & Config
   - `2` — General Flows & Domain (Foundation)
   - `3` — Database Layer
   - `4a` — Service Schedules
   - `4b` — Prayer Request Submission
   - `4c` — Counseling Schedule
   - `4d` — Feedback & Testimony
   - `4e` — MVS & Org Chart
   - `4f` — Daily Bible Reading (uses `daily_devotions` data)
   - `4g` — Bible Study Interest
   - `4h` — Online Donations
   - `4i` — Events & Newsletter
   - `4j` — Ministry Management
   - `4k` — Missions Training
   - `5` — FAQ Docs & Enterprise Search
   - `6` — E2E Tests
   - `7` — Human Handoff & Polish

2. **Read CLAUDE.md** for the full phase specification.

3. **Check current state** — Glob/Grep the project to see what's already been built for this phase to avoid duplicating work.

4. **Execute the phase steps** using the appropriate specialized agents:
   - Flows → use the `flow-builder` agent
   - Domain files → use the `domain-builder` agent
   - Actions → use the `action-builder` agent
   - DB layer → use the `db-builder` agent
   - FAQ docs → use the `faq-writer` agent
   - Tests → use the `test-builder` agent

5. **Report** — Summarize all files created/modified in this phase.

## Notes

- For Phase 3 (DB layer): use actual CSV schemas from `db/*_rows.csv` — they contain the real ABCMI data structure
- For Phase 4f (Daily Bible Reading): the CSV is `daily_devotions_rows.csv`, not `bible_readings_rows.csv`
- For Phase 4e (MVS): `church_vmd_rows.csv` has fields `mission_body`, `vision_body`, `driving_force` — NOT `statement_of_faith`
