---
name: validate
description: Validate Rasa project files — checks config, domain, flows, and action consistency for the ABCMI church chatbot.
user-invocable: true
allowed-tools: Bash, Read, Glob, Grep
---

# Validate ABCMI Church Chatbot Project

Run validation checks on the Rasa project to catch issues before training.

## Steps

1. **Run Rasa validation** (if rasa is installed):
   ```bash
   rasa data validate
   ```

2. **Manual consistency checks** — Even if rasa CLI isn't available, perform these:

   a. **Actions declared but not implemented**:
      - Grep all `actions:` lists in `domain/**/*.yml`
      - Check each action has a corresponding Python class in `actions/` where `name()` returns that action ID

   b. **Responses referenced but not defined**:
      - Grep all `action: utter_` and `utter:` references in `data/**/*.yml`
      - Check each has a matching `utter_` key in `domain/**/*.yml` under `responses:`

   c. **Slots collected but not defined**:
      - Grep all `collect:` steps in `data/**/*.yml`
      - Check each slot is defined in `domain/**/*.yml` under `slots:`

   d. **Missing `__init__.py`**:
      - Check every subdirectory in `actions/` has an `__init__.py`

   e. **Sub-flows called but not defined**:
      - Grep all `call:` steps in `data/**/*.yml`
      - Check each referenced flow exists in `data/**/*.yml`

   f. **Domain version check**:
      - All domain files should start with `version: "3.1"`

3. **Report results** — List all issues found, grouped by category. If no issues, confirm the project is valid.
