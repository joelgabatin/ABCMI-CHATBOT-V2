Start the ABCMI church chatbot for interactive testing or REST API use.

## Steps

1. **Verify a trained model exists**:
   ```bash
   ls models/
   ```
   If no model, run `/train` first.

2. **Choose mode**:

   **Interactive shell (recommended for development)**:
   ```bash
   rasa inspect
   ```

   **REST API with CORS for web clients**:
   ```bash
   rasa run --enable-api --cors "*"
   ```

   **REST API on a custom port**:
   ```bash
   rasa run --enable-api --cors "*" --port 5005
   ```

3. **Reminder** — The action server (`rasa run actions`) must be running in a separate terminal before starting the bot if any flows use custom actions.

4. **Test the bot** — Try these starter messages:
   - "Hello" → should trigger welcome/greeting flow
   - "What are your service times?" → should trigger service_schedule flow
   - "I want to submit a prayer request" → should trigger prayer_request flow
   - "Tell me about ABCMI" → should trigger about/MVS flow
   - "Show me upcoming events" → should trigger events_list flow
