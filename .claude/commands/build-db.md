Build or update the database layer — Pydantic models in actions/db.py and JSON seed files in db/.

## What this command does

Ensures `actions/db.py` has correct Pydantic models and CRUD functions for all entities based on the actual CSV schemas in `db/`. Also ensures JSON seed files exist.

## Steps

1. **Check JSON seed files** — If `db/*.json` files are missing, run `/csv-to-json` first to generate them from the CSV source files.

2. **Read current `actions/db.py`** — Understand what models and functions already exist.

3. **Verify or add models** for each entity below, based on actual CSV column schemas:

### Entity Models (based on CSV schemas)

| Model | JSON File | Key Fields |
|-------|-----------|------------|
| `Region` | `regions.json` | `id`, `name` |
| `Branch` | `branches.json` | `id`, `name`, `location`, `status`, `member_count`, `established`, `region_id`, `maps_url` |
| `Pastor` | `pastors.json` | `id`, `name`, `role`, `email`, `phone`, `branch_id`, `status`, `joined_year` |
| `Ministry` | `ministries.json` | `id`, `name`, `description`, `meeting_time`, `overseer`, `co_leader`, `location`, `contact`, `slug`, `activities` (list) |
| `MinistryEvent` | `ministry_events.json` | `id`, `branch_ministry_id`, `title`, `date`, `time`, `location`, `event_description`, `type` |
| `ServiceSchedule` | `service_schedules.json` | `id`, `branch_id`, `day`, `time`, `type`, `description` |
| `BibleStudyGroup` | `bible_study_groups.json` | `id`, `name`, `branch`, `leader`, `topic`, `schedule`, `time`, `location`, `members`, `max_members`, `status`, `description` |
| `BibleStudyRequest` | `bible_study_requests.json` | `id`, `request_type`, `name`, `email`, `phone`, `branch`, `preferred_group`, `preferred_day`, `preferred_time`, `message`, `status`, `group_id` |
| `CounselingRequest` | `counseling_requests.json` | `id`, `full_name`, `contact_number`, `address`, `facebook_account`, `preferred_date`, `preferred_time`, `counseling_type`, `is_member`, `concern`, `status` |
| `DailyDevotion` | `daily_devotions.json` | `id`, `date`, `title`, `scripture`, `scripture_text`, `reflection`, `featured_verse`, `featured_verse_ref`, `published`, `featured`, `author`, `status` |
| `Testimony` | `testimonies.json` | `id`, `author`, `branch`, `category`, `title`, `content`, `status`, `anonymous`, `is_member`, `likes` |
| `ChurchBelief` | `church_beliefs.json` | `id`, `belief`, `sort_order` |
| `ChurchHistory` | `church_history.json` | `id`, `year`, `event`, `sort_order` |
| `ChurchVMD` | `church_vmd.json` | `mission_body`, `vision_body`, `driving_force` |
| `PrayerRequest` | `prayer_requests.json` | `name`, `request_text`, `is_anonymous`, `date` |
| `Feedback` | `feedback.json` | `text`, `rating`, `date` |
| `Subscriber` | `newsletter_subscribers.json` | `name`, `email`, `date` |

4. **Verify or add CRUD functions**:
   - Read-only: `get_<entity>(session_id)` — returns list or single object
   - Writable: `add_<entity>(session_id, item)` — appends and saves
   - Filter helpers where useful: `get_devotion_by_date(session_id, date)`, `get_branches_by_region(session_id, region_id)`

5. **Report** — List all models and functions added or verified.
