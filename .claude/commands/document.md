Generate or update documentation for a feature, the full project, or a specific file.

Arguments: `$ARGUMENTS` (optional: feature name, "all", "readme", or "api")

## What this command does

Uses the `doc-writer` agent to produce developer documentation. Parse the argument:
- `readme` → generate/update the project `README.md`
- `api` → generate/update `docs/dev/api_reference.md` from all action files
- `all` → generate README + api reference + flow diagrams for every implemented feature
- `<feature>` (e.g. `prayer`, `counseling`) → generate flow diagram + inline docs for that feature
- No argument → ask the user what to document

## Steps

1. **Read source files first** — Never document from memory. Read the actual flow YAML, domain YAML, and action Python file for the target feature.

2. **Generate documentation** using the `doc-writer` agent patterns:
   - README goes to project root `README.md`
   - Feature flow diagrams go to `docs/dev/flows/<feature>.md`
   - API reference goes to `docs/dev/api_reference.md`
   - Inline comments are added directly to Python files

3. **Cross-check accuracy** — Verify every slot name, action name, and response ID in the docs matches what's in the actual code.

4. **Report** — List all files created or updated.
