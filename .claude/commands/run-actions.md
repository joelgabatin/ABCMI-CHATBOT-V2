Start the Rasa action server for the ABCMI church chatbot.

## Steps

1. **Check prerequisites**:
   - Verify `actions/` directory exists and has Python files
   - Verify `endpoints.yml` exists and has `action_endpoint` configured
   - Verify `actions/db.py` exists

2. **Run the action server**:
   ```bash
   rasa run actions --debug
   ```

   Or without debug output:
   ```bash
   rasa run actions
   ```

3. **If action server fails to start**, check for:
   - Missing `__init__.py` in any `actions/` subdirectory
   - Import errors in action files (check `actions/db.py` imports)
   - Port already in use (default port 5055) — suggest `rasa run actions --port 5056`

4. **Keep running** — The action server must stay running while testing the bot. Open a second terminal for `rasa run` or `rasa inspect`.
