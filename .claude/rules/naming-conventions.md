# Naming Conventions for ABCMI Church Chatbot

## File Naming
- All YAML and Python files use `snake_case.yml` / `snake_case.py`
- Directory names are lowercase single words: `prayer/`, `counseling/`, `ministry/`

## Slot Naming
- Use domain-specific prefixes to avoid collisions:
  - `prayer_` — prayer_name, prayer_request_text, prayer_is_anonymous
  - `counseling_` — counseling_date, counseling_time, counseling_topic, counseling_type
  - `feedback_` — feedback_text, feedback_rating
  - `testimony_` — testimony_name, testimony_text, testimony_category
  - `event_` — event_name, event_date, event_type
  - `ministry_` — ministry_choice, ministry_role, ministry_slug
  - `bible_study_` — bible_study_group, bible_study_day, bible_study_request_type
  - `donation_` — donation_method
  - `newsletter_` — newsletter_email
  - `branch_` — branch_id, branch_name (for multi-branch selection)
  - `pastor_` — pastor_name, pastor_role (when displaying leadership)
  - `devotion_` — devotion_date, devotion_title (for daily devotional)
  - `region_` — region_id, region_name
- Shared slots (no prefix): confirmation, date, time, full_name, email, phone, return_value, branch_id

## Flow IDs
- Snake_case matching the feature: `prayer_request`, `counseling_schedule`, `service_schedule`
- Sub-flows use descriptive names: `confirm_prayer_submission`, `select_counseling_slot`

## Action Names
- Snake_case verbs: `submit_prayer_request`, `list_counseling_slots`, `get_service_schedule`
- Prefix with verb: `get_`, `list_`, `submit_`, `register_`, `subscribe_`

## Response IDs
- `utter_<descriptive>` for messages: `utter_prayer_submitted`, `utter_service_times`
- `utter_ask_<slot>` for slot collection prompts: `utter_ask_prayer_name`

## Python Classes
- PascalCase of action name: `SubmitPrayerRequest`, `ListCounselingSlots`

## Database
- JSON files: `snake_case.json` — `prayer_requests.json`, `counseling_slots.json`
- Pydantic models: PascalCase — `PrayerRequest`, `CounselingSlot`, `Service`
- DB functions: `get_<entity>()`, `add_<entity>()`, `write_<entity>()`
