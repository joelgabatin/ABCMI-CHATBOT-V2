import os
import shutil
import tempfile
from typing import Any, List, Optional

from pydantic import BaseModel

from rasa.nlu.utils import write_json_to_file
from rasa.shared.utils.io import read_json_file

ORIGIN_DB_PATH = "db"

# ── File name constants ──────────────────────────────────────────────────────
BRANCHES = "branches.json"
PASTORS = "pastors.json"
MINISTRIES = "ministries.json"
MINISTRY_EVENTS = "ministry_events.json"
SERVICE_SCHEDULES = "service_schedules.json"
BIBLE_STUDY_GROUPS = "bible_study_groups.json"
DAILY_DEVOTIONS = "daily_devotions.json"
TESTIMONIES = "testimonies.json"
CHURCH_BELIEFS = "church_beliefs.json"
CHURCH_HISTORY = "church_history.json"
CHURCH_VMD = "church_vmd.json"
DONATION_INFO = "donation_info.json"
PRAYER_REQUESTS = "prayer_requests.json"
FEEDBACK = "feedback.json"
NEWSLETTER_SUBSCRIBERS = "newsletter_subscribers.json"
COUNSELING_REQUESTS = "counseling_requests.json"
BIBLE_STUDY_REQUESTS = "bible_study_requests.json"


# ── Pydantic models ──────────────────────────────────────────────────────────

class Branch(BaseModel):
    id: int
    name: str
    location: str
    status: str
    member_count: int
    established: Optional[int] = None
    region_id: Optional[int] = None
    maps_url: Optional[str] = None


class Pastor(BaseModel):
    id: int
    name: str
    role: str
    email: Optional[str] = None
    phone: Optional[str] = None
    branch_id: Optional[int] = None
    status: str
    joined_year: Optional[int] = None


class Ministry(BaseModel):
    id: int
    name: str
    description: str
    meeting_time: str
    overseer: Optional[str] = None
    co_leader: Optional[str] = None
    location: Optional[str] = None
    contact: Optional[str] = None
    slug: Optional[str] = None
    activities: Optional[List[str]] = None
    visible: bool = True


class MinistryEvent(BaseModel):
    id: int
    branch_ministry_id: int
    title: str
    date: str
    time: str
    location: str
    event_description: str
    type: str


class ServiceSchedule(BaseModel):
    id: int
    branch_id: int
    day: str
    time: str
    type: str
    description: Optional[str] = None


class BibleStudyGroup(BaseModel):
    id: int
    name: str
    branch: str
    leader: str
    topic: str
    schedule: str
    time: str
    location: str
    members: int
    max_members: int
    status: str
    description: Optional[str] = None


class DailyDevotion(BaseModel):
    id: int
    date: str
    title: str
    scripture: str
    scripture_text: str
    reflection: str
    featured_verse: str
    featured_verse_ref: str
    published: bool
    author: Optional[str] = None
    status: str


class Testimony(BaseModel):
    id: Optional[int] = None
    author: str
    email: Optional[str] = None
    branch: Optional[str] = None
    category: Optional[str] = None
    title: str
    content: str
    status: str = "pending"
    anonymous: bool = False
    is_member: bool = False


class ChurchBelief(BaseModel):
    id: int
    belief: str
    sort_order: int


class ChurchHistory(BaseModel):
    id: int
    year: int
    event: str
    sort_order: int


class ChurchVMD(BaseModel):
    id: int
    mission_body: str
    vision_body: str
    driving_force: str


class DonationMethod(BaseModel):
    type: str
    link: Optional[str] = None
    instructions: str


class DonationInfo(BaseModel):
    methods: List[DonationMethod]


class PrayerRequest(BaseModel):
    id: Optional[int] = None
    name: str
    request_text: str
    is_anonymous: bool = False
    branch: Optional[str] = None
    submitted_at: Optional[str] = None


class FeedbackEntry(BaseModel):
    id: Optional[int] = None
    rating: str
    comment: Optional[str] = None
    submitted_at: Optional[str] = None


class NewsletterSubscriber(BaseModel):
    id: Optional[int] = None
    full_name: str
    email: str
    subscribed_at: Optional[str] = None


class CounselingRequest(BaseModel):
    id: Optional[int] = None
    full_name: str
    contact_number: Optional[str] = None
    preferred_date: Optional[str] = None
    preferred_time: Optional[str] = None
    counseling_type: str = "face-to-face"
    concern: Optional[str] = None
    is_member: bool = False
    status: str = "pending"
    submitted_at: Optional[str] = None


class BibleStudyRequest(BaseModel):
    id: Optional[int] = None
    request_type: str = "join"
    name: str
    email: Optional[str] = None
    phone: Optional[str] = None
    branch: Optional[str] = None
    preferred_group: Optional[str] = None
    preferred_day: Optional[str] = None
    preferred_time: Optional[str] = None
    message: Optional[str] = None
    status: str = "pending"
    submitted_at: Optional[str] = None


# ── Session-scoped file helpers ──────────────────────────────────────────────

def get_session_db_path(session_id: str) -> str:
    tempdir = tempfile.gettempdir()
    project_name = "abcmi-church-agent"
    return os.path.join(tempdir, project_name, session_id)


def prepare_db_file(session_id: str, db: str) -> str:
    session_db_path = get_session_db_path(session_id)
    os.makedirs(session_db_path, exist_ok=True)
    destination_file = os.path.join(session_db_path, db)
    if not os.path.exists(destination_file):
        origin_file = os.path.join(ORIGIN_DB_PATH, db)
        shutil.copy(origin_file, destination_file)
    return destination_file


def read_db(session_id: str, db: str) -> Any:
    db_file = prepare_db_file(session_id, db)
    return read_json_file(db_file)


def write_db(session_id: str, db: str, data: Any) -> None:
    db_file = prepare_db_file(session_id, db)
    write_json_to_file(db_file, data)


# ── Read functions (seed data) ───────────────────────────────────────────────

def get_branches(session_id: str) -> List[Branch]:
    return [Branch(**item) for item in read_db(session_id, BRANCHES)]


def get_pastors(session_id: str) -> List[Pastor]:
    return [Pastor(**item) for item in read_db(session_id, PASTORS)]


def get_ministries(session_id: str) -> List[Ministry]:
    return [Ministry(**item) for item in read_db(session_id, MINISTRIES)]


def get_ministry_events(session_id: str) -> List[MinistryEvent]:
    return [MinistryEvent(**item) for item in read_db(session_id, MINISTRY_EVENTS)]


def get_service_schedules(session_id: str) -> List[ServiceSchedule]:
    return [ServiceSchedule(**item) for item in read_db(session_id, SERVICE_SCHEDULES)]


def get_bible_study_groups(session_id: str) -> List[BibleStudyGroup]:
    return [BibleStudyGroup(**item) for item in read_db(session_id, BIBLE_STUDY_GROUPS)]


def get_daily_devotions(session_id: str) -> List[DailyDevotion]:
    return [DailyDevotion(**item) for item in read_db(session_id, DAILY_DEVOTIONS)]


def get_church_beliefs(session_id: str) -> List[ChurchBelief]:
    return [ChurchBelief(**item) for item in read_db(session_id, CHURCH_BELIEFS)]


def get_church_history(session_id: str) -> List[ChurchHistory]:
    return [ChurchHistory(**item) for item in read_db(session_id, CHURCH_HISTORY)]


def get_church_vmd(session_id: str) -> ChurchVMD:
    data = read_db(session_id, CHURCH_VMD)
    return ChurchVMD(**data)


def get_donation_info(session_id: str) -> DonationInfo:
    data = read_db(session_id, DONATION_INFO)
    return DonationInfo(**data)


def get_testimonies(session_id: str) -> List[Testimony]:
    return [Testimony(**item) for item in read_db(session_id, TESTIMONIES)]


# ── Write functions (user submissions) ──────────────────────────────────────

def get_prayer_requests(session_id: str) -> List[PrayerRequest]:
    return [PrayerRequest(**item) for item in read_db(session_id, PRAYER_REQUESTS)]


def add_prayer_request(session_id: str, request: PrayerRequest) -> None:
    requests = get_prayer_requests(session_id)
    request.id = len(requests) + 1
    requests.append(request)
    write_db(session_id, PRAYER_REQUESTS, [r.dict() for r in requests])


def get_feedback(session_id: str) -> List[FeedbackEntry]:
    return [FeedbackEntry(**item) for item in read_db(session_id, FEEDBACK)]


def add_feedback(session_id: str, entry: FeedbackEntry) -> None:
    entries = get_feedback(session_id)
    entry.id = len(entries) + 1
    entries.append(entry)
    write_db(session_id, FEEDBACK, [e.dict() for e in entries])


def get_newsletter_subscribers(session_id: str) -> List[NewsletterSubscriber]:
    return [NewsletterSubscriber(**item) for item in read_db(session_id, NEWSLETTER_SUBSCRIBERS)]


def add_newsletter_subscriber(session_id: str, subscriber: NewsletterSubscriber) -> None:
    subscribers = get_newsletter_subscribers(session_id)
    subscriber.id = len(subscribers) + 1
    subscribers.append(subscriber)
    write_db(session_id, NEWSLETTER_SUBSCRIBERS, [s.dict() for s in subscribers])


def get_counseling_requests(session_id: str) -> List[CounselingRequest]:
    return [CounselingRequest(**item) for item in read_db(session_id, COUNSELING_REQUESTS)]


def add_counseling_request(session_id: str, request: CounselingRequest) -> None:
    requests = get_counseling_requests(session_id)
    request.id = len(requests) + 1
    requests.append(request)
    write_db(session_id, COUNSELING_REQUESTS, [r.dict() for r in requests])


def get_bible_study_requests(session_id: str) -> List[BibleStudyRequest]:
    return [BibleStudyRequest(**item) for item in read_db(session_id, BIBLE_STUDY_REQUESTS)]


def add_bible_study_request(session_id: str, request: BibleStudyRequest) -> None:
    requests = get_bible_study_requests(session_id)
    request.id = len(requests) + 1
    requests.append(request)
    write_db(session_id, BIBLE_STUDY_REQUESTS, [r.dict() for r in requests])


def add_testimony(session_id: str, testimony: Testimony) -> None:
    testimonies = get_testimonies(session_id)
    testimony.id = len(testimonies) + 1
    testimonies.append(testimony)
    write_db(session_id, TESTIMONIES, [t.dict() for t in testimonies])
