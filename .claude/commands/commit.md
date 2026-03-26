Stage and commit current changes with a conventional commit message.

Arguments: `$ARGUMENTS` (optional: commit message hint or scope, e.g. "prayer feature" or "fix counseling slot")

## What this command does

Uses the `git-commit` agent to review changes, write a well-structured commit message, and create the commit.

## Steps

1. **Run `git status` and `git diff --stat`** to see what changed.

2. **Review changes** — Read the actual diff to understand the nature of changes (new feature, fix, data, docs, etc.)

3. **Safety checks** before staging:
   - Confirm `.env` is NOT staged (contains OPENAI_API_KEY)
   - Confirm `models/` is NOT staged (large Rasa binaries)
   - Confirm no secrets or hardcoded credentials in staged files

4. **Categorize and stage** related files together. Prefer atomic commits (one logical change per commit).

5. **Write the commit message** following Conventional Commits:
   ```
   <type>(<scope>): <short summary>

   <optional body>

   Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>
   ```

   Types: `feat`, `fix`, `data`, `docs`, `test`, `refactor`, `config`, `chore`, `style`
   Scopes: `prayer`, `counseling`, `bible`, `ministry`, `events`, `services`, `db`, `faq`, `config`, `general`

6. **Create the commit** and confirm with `git status`.

7. If there are multiple unrelated changes, split them into separate commits and ask the user to confirm before each.
