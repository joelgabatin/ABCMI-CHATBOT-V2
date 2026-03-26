Run a security audit on the ABCMI church chatbot codebase.

Arguments: `$ARGUMENTS` (optional: "full", "secrets", "privacy", "deps", or a specific file path)

## What this command does

Uses the `security-auditor` agent to scan the codebase for security vulnerabilities and produce a structured report. **Does not modify any files** — report only.

## Audit Modes

- No argument or `full` → complete audit (all checks below)
- `secrets` → only scan for hardcoded credentials and `.gitignore` gaps
- `privacy` → only audit sensitive data handling (prayer requests, counseling, testimonies)
- `deps` → only check `pip audit` and outdated packages
- `<file>` → audit a specific file for security issues

## Checks Performed

1. **Secrets scan** — Grep for hardcoded API keys, passwords, tokens in all files
2. **`.gitignore` completeness** — Verify `.env`, `models/`, `__pycache__` are excluded
3. **Sensitive data handling** — Anonymous prayer requests, counseling confidentiality, testimony privacy
4. **Path traversal** — `session_id` sanitization in `actions/db.py`
5. **Input validation** — Slot values validated before writing to JSON
6. **Dependency vulnerabilities** — `pip audit` for CVEs
7. **CORS / API exposure** — REST endpoint configuration
8. **Church-specific risks** — Member data, contact info leakage, youth group concerns

## Report Format

Findings are grouped by severity:
- **CRITICAL** — Fix before any deployment
- **HIGH** — Fix before production
- **MEDIUM** — Fix in next sprint
- **LOW** — Informational / dev-only acceptable
- **PASS** — No issue found

Each finding includes: file path, line number, description, and recommended fix.
