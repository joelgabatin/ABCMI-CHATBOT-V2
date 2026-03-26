# ABCMI Church Chatbot — Rasa Pro Development Guide

## Project Overview

Build a Rasa Pro CALM chatbot for **ABCMI** (church website assistant) that helps members and visitors with church information, spiritual resources, event registration, prayer requests, donations, and ministry engagement. Architecture mirrors the Rasa Pro finance template structure.

---

## Target File Structure

```
ABCMI-CHURCH-AGENT/
├── config.yml                  # Pipeline + policies + model groups
├── credentials.yml             # REST channel + Rasa Enterprise
├── endpoints.yml               # Action server + NLG rephraser + model groups
├── pyproject.toml               # Python >=3.10, rasa-pro>=3.15
├── .env                         # OPENAI_API_KEY
├── .python-version
│
├── data/                        # ── FLOWS (Business Logic) ──
│   ├── prayer/
│   │   └── prayer_request.yml             # Submit a prayer request
│   ├── counseling/
│   │   └── counseling_schedule.yml        # View/book counseling sessions
│   ├── feedback/
│   │   ├── feedback_submission.yml        # Submit feedback
│   │   └── testimony_submission.yml       # Share a testimony
│   ├── about/
│   │   ├── mvs_section.yml                # Mission, Vision, Statement of Faith
│   │   └── org_chart.yml                  # Organizational chart / leadership
│   ├── services/
│   │   └── service_schedule.yml           # Weekly service times & locations
│   ├── bible/
│   │   ├── daily_bible_reading.yml        # Today's Bible reading
│   │   └── bible_study_interest.yml       # Sign up for Bible study groups
│   ├── donations/
│   │   └── online_donation.yml            # Giving/tithes info & links
│   ├── events/
│   │   ├── events_list.yml                # Upcoming events
│   │   └── newsletter_signup.yml          # Subscribe to newsletter
│   ├── ministry/
│   │   ├── ministry_list.yml              # Browse ministries
│   │   ├── ministry_signup.yml            # Join/volunteer for a ministry
│   │   └── missions_training.yml          # Missions training programs
│   ├── general/
│   │   ├── hello.yml                      # Greeting
│   │   ├── goodbye.yml                    # Farewell
│   │   ├── help.yml                       # Show capabilities
│   │   ├── welcome.yml                    # Session start welcome
│   │   ├── bot_challenge.yml              # "Are you a bot?"
│   │   ├── feedback.yml                   # User satisfaction feedback
│   │   └── human_handoff.yml              # Transfer to church staff
│   └── system/patterns/
│       ├── pattern_session_start.yml
│       ├── pattern_completed.yml
│       ├── pattern_correction.yml
│       └── pattern_search.yml
│
├── domain/                      # ── SLOTS, RESPONSES, ACTIONS ──
│   ├── prayer/
│   │   └── prayer_request.yml
│   ├── counseling/
│   │   └── counseling_schedule.yml
│   ├── feedback/
│   │   ├── feedback_submission.yml
│   │   └── testimony_submission.yml
│   ├── about/
│   │   ├── mvs_section.yml
│   │   └── org_chart.yml
│   ├── services/
│   │   └── service_schedule.yml
│   ├── bible/
│   │   ├── daily_bible_reading.yml
│   │   └── bible_study_interest.yml
│   ├── donations/
│   │   └── online_donation.yml
│   ├── events/
│   │   ├── events_list.yml
│   │   └── newsletter_signup.yml
│   ├── ministry/
│   │   ├── ministry_list.yml
│   │   ├── ministry_signup.yml
│   │   └── missions_training.yml
│   └── general/
│       ├── _shared.yml                    # Common slots: confirmation, date, time, etc.
│       ├── welcome.yml                    # church_name, agent_name, skills_summary slots
│       ├── bot_challenge.yml
│       ├── cannot_handle.yml
│       ├── feedback.yml
│       ├── goodbye.yml
│       ├── help.yml
│       └── human_handoff.yml
│
├── actions/                     # ── CUSTOM ACTIONS (Python) ──
│   ├── __init__.py
│   ├── db.py                              # DB layer (JSON-based, per-session)
│   ├── prayer/
│   │   ├── __init__.py
│   │   └── submit_prayer_request.py
│   ├── counseling/
│   │   ├── __init__.py
│   │   └── list_counseling_slots.py
│   ├── feedback/
│   │   ├── __init__.py
│   │   ├── submit_feedback.py
│   │   └── submit_testimony.py
│   ├── bible/
│   │   ├── __init__.py
│   │   ├── get_daily_reading.py
│   │   └── register_bible_study.py
│   ├── donations/
│   │   ├── __init__.py
│   │   └── get_donation_info.py
│   ├── events/
│   │   ├── __init__.py
│   │   ├── list_events.py
│   │   └── subscribe_newsletter.py
│   ├── ministry/
│   │   ├── __init__.py
│   │   ├── list_ministries.py
│   │   ├── signup_ministry.py
│   │   └── list_missions_training.py
│   ├── services/
│   │   ├── __init__.py
│   │   └── get_service_schedule.py
│   ├── about/
│   │   ├── __init__.py
│   │   ├── get_mvs.py
│   │   └── get_org_chart.py
│   └── general/
│       ├── __init__.py
│       └── action_human_handoff.py
│
├── db/                          # ── SEED DATA (JSON) ──
│   ├── services.json            # [{day, time, service_type, location}]
│   ├── events.json              # [{title, date, time, location, description}]
│   ├── ministries.json          # [{name, description, leader, contact}]
│   ├── counseling_slots.json    # [{counselor, date, time, available}]
│   ├── bible_readings.json      # [{date, book, chapter, verses, theme}]
│   ├── bible_studies.json       # [{name, day, time, leader, topic}]
│   ├── missions_training.json   # [{program, date, description, contact}]
│   ├── org_chart.json           # [{role, name, ministry, contact}]
│   ├── mvs.json                 # {mission, vision, statement_of_faith}
│   ├── donation_info.json       # {methods: [{type, link, instructions}]}
│   ├── prayer_requests.json     # [] (starts empty, collects submissions)
│   ├── testimonies.json         # [] (starts empty)
│   ├── feedback.json            # [] (starts empty)
│   └── newsletter_subscribers.json  # [] (starts empty)
│
├── docs/                        # ── FAQ DOCS (for EnterpriseSearchPolicy) ──
│   └── abcmi_faq/
│       ├── about/
│       │   ├── church_history.txt
│       │   ├── mission_vision.txt
│       │   └── beliefs.txt
│       ├── services/
│       │   ├── worship_services.txt
│       │   └── special_services.txt
│       ├── giving/
│       │   ├── tithes_offerings.txt
│       │   └── donation_methods.txt
│       ├── ministries/
│       │   ├── ministry_overview.txt
│       │   └── volunteer_opportunities.txt
│       └── spiritual_life/
│           ├── prayer_ministry.txt
│           ├── bible_study_groups.txt
│           └── counseling_services.txt
│
├── prompts/
│   └── rephraser_church_personality_prompt.jinja2   # Warm, welcoming church tone
│
└── tests/e2e_test_cases/without_stub/
    ├── prayer/
    │   └── prayer_request.yml
    ├── counseling/
    │   └── counseling_schedule.yml
    ├── services/
    │   └── service_schedule.yml
    ├── events/
    │   └── events_list.yml
    ├── ministry/
    │   └── ministry_signup.yml
    ├── bible/
    │   └── daily_bible_reading.yml
    └── general/
        ├── hello.yml
        ├── goodbye.yml
        └── human_handoff.yml
```

---

## Build Order (Phases)

### Phase 1 — Scaffold & Config
1. Create project root `ABCMI-CHURCH-AGENT/`
2. Create `pyproject.toml` (rasa-pro>=3.15, python>=3.10)
3. Create `config.yml` with `SearchReadyLLMCommandGenerator`, `FlowPolicy`, `EnterpriseSearchPolicy`
4. Create `endpoints.yml` with action module, NLG rephraser, model groups
5. Create `credentials.yml` (REST channel)
6. Create `.env` with `OPENAI_API_KEY` placeholder
7. Create `prompts/rephraser_church_personality_prompt.jinja2`

### Phase 2 — General Flows & Domain (Foundation)
1. `domain/general/_shared.yml` — Common slots: `confirmation`, `date`, `time`, `email`, `phone`, `full_name`
2. `domain/general/welcome.yml` — `church_name` (ABCMI), `agent_name`, `skills_summary`, `example_questions` slots + greeting responses
3. General flows: `hello`, `goodbye`, `help`, `welcome`, `bot_challenge`, `human_handoff`, `feedback`
4. System patterns: `pattern_session_start`, `pattern_completed`, `pattern_correction`, `pattern_search`

### Phase 3 — Database Layer
1. `actions/db.py` — Pydantic models + JSON read/write with per-session temp copies
2. All seed JSON files in `db/`

### Phase 4 — Feature Flows (by domain)
Build each feature as a triplet: **flow** (`data/`) + **domain** (`domain/`) + **action** (`actions/`)

#### 4a. Service Schedules
- Flow: fetch and display service times
- Action: `get_service_schedule` reads `db/services.json`
- Domain: slots (none needed — static display), responses

#### 4b. Prayer Request Submission
- Flow: collect `prayer_name`, `prayer_request_text`, `prayer_is_anonymous` → confirm → submit
- Action: `submit_prayer_request` writes to `db/prayer_requests.json`
- Domain: slots (`from_llm`), responses, action declaration

#### 4c. Counseling Schedule
- Flow: list available counseling slots → optionally book
- Action: `list_counseling_slots` reads `db/counseling_slots.json`
- Domain: slots, responses

#### 4d. Feedback & Testimony
- Flow (feedback): collect `feedback_text`, `feedback_rating` → confirm → submit
- Flow (testimony): collect `testimony_name`, `testimony_text` → confirm → submit
- Actions: write to respective JSON files

#### 4e. MVS & Org Chart
- Flow (MVS): display mission, vision, statement of faith
- Flow (Org Chart): display leadership / org structure
- Actions: read from `db/mvs.json`, `db/org_chart.json`

#### 4f. Daily Bible Reading
- Flow: fetch today's reading by date
- Action: `get_daily_reading` reads `db/bible_readings.json`, filters by current date

#### 4g. Bible Study Interest
- Flow: collect `full_name`, `email`, `preferred_study_group` → confirm → register
- Action: `register_bible_study` writes to DB

#### 4h. Online Donations
- Flow: display giving methods and links
- Action: `get_donation_info` reads `db/donation_info.json`

#### 4i. Events & Newsletter
- Flow (events): list upcoming events, optionally filter by date
- Flow (newsletter): collect `email`, `full_name` → subscribe
- Actions: read events, write subscriber

#### 4j. Ministry Management
- Flow (list): browse available ministries
- Flow (signup): collect `full_name`, `email`, `ministry_choice` → confirm → register
- Actions: read ministries, write volunteer signup

#### 4k. Missions Training
- Flow: list training programs, show details
- Action: `list_missions_training` reads `db/missions_training.json`

### Phase 5 — FAQ Docs & Enterprise Search
1. Write `.txt` FAQ files in `docs/abcmi_faq/`
2. Verify `EnterpriseSearchPolicy` config points to `./docs`

### Phase 6 — E2E Tests
1. Write test YAML files for each major flow

### Phase 7 — Human Handoff & Polish
1. `action_human_handoff.py` implementation
2. Cannot-handle / fallback responses
3. Review all `metadata.rephrase: True` tags

---

## Rasa CALM Conventions (follow the banking template)

### Flow File Pattern (`data/<domain>/<feature>.yml`)
```yaml
flows:
  <flow_id>:
    name: <human readable name>
    description: |
      <What this flow does — the LLM uses this to decide when to trigger it>
    steps:
      - collect: <slot_name>                    # Ask user for info (LLM extracts)
        description: <what this slot means>     # Helps LLM extract correctly
      - action: <action_name>                   # Run custom action
        next:
          - if: <condition>                     # Branch on slot values
            then: <step_id or action>
          - else: <step_id or action>
      - call: <sub_flow_id>                     # Call another flow
        next: END
```

### Domain File Pattern (`domain/<domain>/<feature>.yml`)
```yaml
version: "3.1"

slots:
  <slot_name>:
    type: text | float | bool | categorical | any
    mappings:
      - type: from_llm        # LLM extracts from user message
      # OR
      - type: controlled       # Only set by custom actions

actions:
  - <action_name>

responses:
  utter_<response_id>:
    - text: "Message with {slot_reference}."
      buttons:                  # Optional
        - payload: "/SetSlots(slot=value)"
          title: "Button Label"
      metadata:                 # Optional
        rephrase: True          # Let NLG rephraser reword this
```

### Custom Action Pattern (`actions/<domain>/<action>.py`)
```python
from typing import Any, Dict, List
from rasa_sdk import Action, Tracker
from rasa_sdk.events import SlotSet
from rasa_sdk.executor import CollectingDispatcher
from actions.db import <model_or_function>

class ActionName(Action):
    def name(self) -> str:
        return "<action_name>"

    def run(
        self, dispatcher: CollectingDispatcher, tracker: Tracker, domain: Dict[str, Any]
    ) -> List[Dict[str, Any]]:
        # Use tracker.sender_id for session-scoped DB
        # Use tracker.get_slot("slot_name") to read slots
        # Return [SlotSet("key", value)] to set slots
        pass
```

### Database Pattern (`actions/db.py`)
```python
# Per-session JSON file storage (copies seed from db/ to temp dir on first access)
# Pydantic BaseModel for each data type
# Functions: get_<entity>(session_id), add_<entity>(session_id, data), write_<entity>(session_id, data)
```

---

## Slot Naming Conventions

| Prefix | Usage | Example |
|--------|-------|---------|
| `prayer_` | Prayer request fields | `prayer_name`, `prayer_request_text`, `prayer_is_anonymous` |
| `counseling_` | Counseling fields | `counseling_date`, `counseling_time` |
| `feedback_` | Feedback fields | `feedback_text`, `feedback_rating` |
| `testimony_` | Testimony fields | `testimony_name`, `testimony_text` |
| `event_` | Event fields | `event_name`, `event_date` |
| `ministry_` | Ministry fields | `ministry_choice`, `ministry_role` |
| `bible_study_` | Bible study fields | `bible_study_group`, `bible_study_day` |
| `donation_` | Donation fields | `donation_method` |
| `newsletter_` | Newsletter fields | `newsletter_email` |

Shared slots (in `_shared.yml`): `confirmation`, `date`, `time`, `full_name`, `email`, `phone`, `return_value`

---

## Key Differences from Banking Template

| Aspect | Banking | Church (ABCMI) |
|--------|---------|----------------|
| `bank_name` slot | "Fenlo" | `church_name` = "ABCMI" |
| `agent_name` slot | "Finley" | Choose a name (e.g., "Grace") |
| Rephraser tone | Professional finance | Warm, welcoming, faith-friendly |
| Data sensitivity | Financial (high) | Community (moderate) — prayer requests need care |
| DB models | MyAccount, Transaction, Contact, Card | Service, Event, Ministry, PrayerRequest, etc. |

---

## Commands Reference

```bash
# Install dependencies
pip install rasa-pro

# Train the model
rasa train

# Run the action server (separate terminal)
rasa run actions

# Start the bot (REST API)
rasa run --enable-api --cors "*"

# Interactive shell testing
rasa inspect

# Run e2e tests
rasa test e2e <path_to_test_file>

# Validate config & domain
rasa data validate
```

---

## Important Rules

1. Every flow MUST have a `description` — the LLM uses it to decide when to trigger the flow
2. Every `collect` step SHOULD have a `description` — helps LLM extract the right value
3. Use `ask_before_filling: true` on confirmation steps to always prompt the user
4. Use `if: False` on sub-flows that should only be called (not triggered directly)
5. Slot mappings: use `from_llm` for user-provided data, `controlled` for action-computed data
6. All actions must be declared in their domain YAML file under `actions:`
7. Keep `__init__.py` in every actions subdirectory
8. Responses that should be reworded by NLG need `metadata: rephrase: True`
9. Buttons use `/SetSlots(slot_name=value)` payload format
10. The `confirmation` slot is shared — reused across flows for yes/no confirmations
