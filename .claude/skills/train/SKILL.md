---
name: train
description: Train the ABCMI church chatbot Rasa model. Runs rasa train and reports results.
user-invocable: true
allowed-tools: Bash, Read
---

# Train ABCMI Church Chatbot

Train the Rasa model for the ABCMI church chatbot.

## Steps

1. **Pre-flight check** — Verify key files exist:
   - `config.yml`
   - At least one flow file in `data/`
   - At least one domain file in `domain/`
   - `.env` file with `OPENAI_API_KEY`

2. **Run training**:
   ```bash
   rasa train
   ```

3. **Report results**:
   - If training succeeded, report the model file location
   - If training failed, analyze the error output and suggest fixes
   - Common issues: missing slot definitions, undeclared actions, YAML syntax errors
