---
paths:
  - "db/**/*.csv"
  - "db/**/*.json"
---

# CSV Data Schema Reference

The `db/` directory contains authoritative CSV exports from the ABCMI church database. These are the actual data schemas — use them when building Pydantic models, JSON seed files, and action logic.

## branches_rows.csv
```
id, name, location, status, member_count, established, created_at, region_id, maps_url
```
- `status`: "active" | "inactive"
- `member_count`: integer
- `established`: integer (year)
- `region_id`: FK → regions

## pastors_rows.csv
```
id, name, role, email, phone, branch_id, status, joined_year, created_at
```
- `role`: "Senior Pastor" | "Associate Pastor" | "Youth Pastor" etc.
- `branch_id`: FK → branches
- `status`: "active" | "inactive"

## regions_rows.csv
```
id, name
```
- Examples: "CAR", "Region I"

## ministries_rows.csv
```
id, name, description, meeting_time, color, icon, visible, overseer, created_at,
long_description, background_image_url, activities, co_leader, location, contact, slug
```
- `activities`: JSON-encoded string array (parse to list)
- `visible`: boolean
- `meeting_time`: human-readable string e.g. "Saturdays, 4:00 PM"

## ministry_events_rows.csv
```
id, branch_ministry_id, title, date, time, location, event_description, type, created_at
```
- `branch_ministry_id`: FK → ministries
- `type`: "Training" | "Service" | "Outreach" etc.
- `date`: YYYY-MM-DD
- `time`: HH:MM (24h)

## service_schedules_rows.csv
```
id, branch_id, day, time, type, description, created_at
```
- `branch_id`: FK → branches
- `day`: "Sunday" | "Wednesday" | "Saturday" etc.
- `time`: "9:00 AM" format
- `type`: "Sunday Worship" | "Bible Study" | "Prayer Meeting" etc.

## bible_study_groups_rows.csv
```
id, name, branch, leader, topic, schedule, time, location, members, max_members,
status, description, start_date, created_at, updated_at
```
- `status`: "active" | "inactive" | "archived"
- `members`, `max_members`: integers
- `schedule`: day name e.g. "Wednesday"

## bible_study_requests_rows.csv
```
id, request_type, name, email, phone, branch, preferred_group, address,
preferred_day, preferred_time, capacity, message, status, admin_notes,
created_at, updated_at, group_id
```
- `request_type`: "join" | "start"
- `status`: "pending" | "approved" | "rejected"
- `group_id`: FK → bible_study_groups (nullable)

## counseling_requests_rows.csv
```
id, full_name, contact_number, address, facebook_account, preferred_date,
preferred_time, counseling_type, is_member, concern, status, admin_notes,
created_at, updated_at
```
- `counseling_type`: "face-to-face" | "video" | "phone"
- `is_member`: boolean
- `status`: "pending" | "approved" | "completed" | "cancelled"

## daily_devotions_rows.csv
```
id, date, title, scripture, scripture_text, reflection, featured_verse,
featured_verse_ref, published, featured, author, status, created_at,
updated_at, schedule_start, schedule_end
```
- `date`: YYYY-MM-DD
- `published`, `featured`: boolean
- `status`: "active" | "inactive" | "draft"
- `author`: pastor name e.g. "Ptr. Ysrael Coyoy"

## testimonies_rows.csv
```
id, author, email, branch, category, title, content, status, anonymous, is_member, likes, created_at, updated_at
```
- `category`: "Healing" | "Provision" | "Salvation" | "Relationship" etc.
- `status`: "pending" | "approved" | "featured"
- `anonymous`, `is_member`: boolean
- `likes`: integer

## church_beliefs_rows.csv
```
id, belief, sort_order
```
- `sort_order`: integer — display order

## church_history_rows.csv
```
id, year, event, sort_order
```
- `year`: integer (e.g. 1984, 1986)

## church_vmd_rows.csv
```
id, mission_body, vision_body, driving_force, updated_at
```
- **Note**: field is `driving_force`, NOT `statement_of_faith`
- Singleton — use row with id=1

## Critical Notes for Builders

1. The VMD model uses `driving_force`, NOT `statement_of_faith` — the CLAUDE.md is outdated on this
2. `daily_devotions` is the actual devotional data source, NOT `bible_readings`
3. Testimonies have a `category` field — use it for filtering (Healing, Provision, etc.)
4. Counseling requests have `counseling_type` (face-to-face/video/phone) — expose this as a choice in the flow
5. Bible study groups have `status` (active/inactive/archived) — only show `active` groups to users
6. Ministries `activities` column is a JSON-encoded string — must be parsed, not displayed raw
