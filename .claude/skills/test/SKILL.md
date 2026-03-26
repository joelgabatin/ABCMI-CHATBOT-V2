---
name: test
description: Run E2E tests for the ABCMI church chatbot. Optionally specify a specific test file or domain.
argument-hint: "[domain or file path]"
user-invocable: true
allowed-tools: Bash, Read, Glob
---

# Run E2E Tests for ABCMI Church Chatbot

Run end-to-end tests for the ABCMI church chatbot. Arguments: `$ARGUMENTS`

## Steps

1. **Determine test scope**:
   - If `$ARGUMENTS` is provided, use it as the test path or domain filter
   - If no arguments, run all tests

2. **Find test files**:
   - If a specific domain was given (e.g., `prayer`), find tests in `tests/e2e_test_cases/without_stub/<domain>/`
   - If a file path was given, use that directly
   - If no arguments, find all `.yml` files under `tests/e2e_test_cases/`

3. **Run tests**:
   ```bash
   rasa test e2e <path_to_test_file>
   ```
   Or for all tests:
   ```bash
   rasa test e2e tests/e2e_test_cases/
   ```

4. **Report results**:
   - List passed/failed test cases
   - For failures, show the expected vs actual conversation flow
   - Suggest fixes for common failure patterns
