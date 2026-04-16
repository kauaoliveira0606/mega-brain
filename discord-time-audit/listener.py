#!/usr/bin/env python3
"""
Listener Bot — continuously polls Discord for check-in responses.

- Reacts ✅ to every team member reply
- Classifies activity via GPT-4o-mini (category + ROI rating)
- Handles carry-forward ("same", "^", "still on this", etc.)
- Marks absent team members as "wasted" after grace period
- Logs everything to data/logs.json

Run continuously:
    python listener.py

Or with a process manager (recommended):
    pm2 start listener.py --interpreter python3 --name time-audit-listener
"""

import json
import os
import sys
import time
from datetime import datetime, timedelta
from pathlib import Path
from urllib.parse import quote

import pytz
import requests
from dotenv import load_dotenv
from openai import OpenAI

# ---------------------------------------------------------------------------
# Setup
# ---------------------------------------------------------------------------

BASE_DIR = Path(__file__).parent
load_dotenv(BASE_DIR / ".env")

with open(BASE_DIR / "config.json") as f:
    config = json.load(f)

DISCORD_TOKEN       = os.getenv("DISCORD_BOT_TOKEN")
OPENAI_API_KEY      = os.getenv("OPENAI_API_KEY")
CHANNEL_ID          = config["channel_id"]
BLOCK_MINUTES       = config["block_duration_minutes"]
GRACE_MINUTES       = config.get("missed_block_grace_minutes", 5)
POLL_INTERVAL       = config.get("poll_interval_seconds", 30)
WORKING_HOURS       = config["working_hours"]
TEAM_MEMBERS        = {m["id"]: m["name"] for m in config["team_members"]}
TZ                  = pytz.timezone(WORKING_HOURS["timezone"])

LOGS_FILE           = BASE_DIR / "data" / "logs.json"
STATE_FILE          = BASE_DIR / "data" / "listener_state.json"
DISCORD_API         = "https://discord.com/api/v10"
CHECKMARK_EMOJI     = "✅"

# Phrases that mean "same as last time" — case-insensitive, stripped
CARRY_FORWARD = {
    "same", "^", "^^", "^^^", "same thing", "same as before",
    "still", "still on this", "still on it", "continuing",
    "ditto", "same here", "+1", "👆",
}

CATEGORIES  = ["deep_work", "meetings", "admin", "communication", "learning", "break", "personal", "wasted"]
ROI_RATINGS = ["high", "medium", "low", "none"]

# ---------------------------------------------------------------------------
# Discord REST client
# ---------------------------------------------------------------------------

class DiscordAPI:
    def __init__(self, token: str):
        self.session = requests.Session()
        self.session.headers.update({
            "Authorization": f"Bot {token}",
            "Content-Type": "application/json",
        })

    def _request(self, method: str, endpoint: str, **kwargs):
        url = f"{DISCORD_API}{endpoint}"
        while True:
            resp = self.session.request(method, url, timeout=10, **kwargs)
            if resp.status_code == 429:
                body = resp.json()
                retry_after = float(body.get("retry_after", 1))
                is_global   = body.get("global", False)
                print(
                    f"[listener] Rate limited {'(global) ' if is_global else ''}"
                    f"— retrying in {retry_after:.1f}s",
                    flush=True,
                )
                time.sleep(retry_after + 0.1)
                continue
            return resp

    def get_messages(self, channel_id: str, after: str = "0", limit: int = 100):
        resp = self._request(
            "GET",
            f"/channels/{channel_id}/messages",
            params={"after": after, "limit": limit},
        )
        if resp.status_code != 200:
            print(f"[listener] get_messages failed: {resp.status_code} {resp.text}", flush=True)
            return []
        # Discord returns newest-first when using 'after'; reverse to process oldest-first
        return list(reversed(resp.json()))

    def add_reaction(self, channel_id: str, message_id: str, emoji: str) -> bool:
        encoded = quote(emoji)
        resp = self._request(
            "PUT",
            f"/channels/{channel_id}/messages/{message_id}/reactions/{encoded}/@me",
        )
        return resp.status_code == 204

    def send_message(self, channel_id: str, content: str) -> dict:
        resp = self._request(
            "POST",
            f"/channels/{channel_id}/messages",
            json={"content": content},
        )
        resp.raise_for_status()
        return resp.json()


# ---------------------------------------------------------------------------
# GPT-4o-mini classifier
# ---------------------------------------------------------------------------

CLASSIFIER_SYSTEM = """You are a productivity classifier for a business operator's time audit system.

Given an activity description, return ONLY valid JSON (no markdown, no explanation) with exactly:
  "category"   — one of: deep_work, meetings, admin, communication, learning, break, personal, wasted
  "roi_rating" — one of: high, medium, low, none

Category definitions:
  deep_work    — Focused revenue-generating work: ads, copy, funnel building, strategy, client calls that move deals
  meetings     — Scheduled calls, video meetings, check-ins not classified as deep_work
  admin        — Paperwork, invoicing, scheduling, filing, tool setup
  communication — Email, Slack, DMs, async messaging (not a live meeting)
  learning     — Research, reading, courses, training, watching educational content
  break        — Rest, food, personal recovery, stepping away
  personal     — Personal tasks during work hours unrelated to business
  wasted       — No clear activity, distracted, unclear, or no response logged

ROI ratings:
  high   — Directly drives or protects revenue
  medium — Supports revenue-generating activities
  low    — Necessary overhead, indirect value
  none   — No measurable business value"""


def classify_activity(description: str, client: OpenAI) -> dict:
    """Call GPT-4o-mini to classify an activity. Returns category + roi_rating."""
    try:
        resp = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": CLASSIFIER_SYSTEM},
                {"role": "user",   "content": f"Activity: {description}"},
            ],
            response_format={"type": "json_object"},
            max_tokens=60,
            temperature=0,
        )
        result = json.loads(resp.choices[0].message.content)
        # Validate — fall back to safe defaults if GPT returns unexpected values
        category   = result.get("category",   "wasted")
        roi_rating = result.get("roi_rating", "none")
        if category   not in CATEGORIES:  category   = "wasted"
        if roi_rating not in ROI_RATINGS: roi_rating = "none"
        return {"category": category, "roi_rating": roi_rating}
    except Exception as e:
        print(f"[listener] classify_activity error: {e}", flush=True)
        return {"category": "wasted", "roi_rating": "none"}


# ---------------------------------------------------------------------------
# State helpers
# ---------------------------------------------------------------------------

def load_state() -> dict:
    if STATE_FILE.exists():
        with open(STATE_FILE) as f:
            return json.load(f)
    return {
        "last_message_id": "0",
        "last_entry_per_user": {},   # user_id -> {description, category, roi_rating}
        "block_responses": {},       # block_iso -> [user_id, ...]
        "checked_blocks": [],        # block_isos already audited for misses
    }


def save_state(state: dict) -> None:
    STATE_FILE.parent.mkdir(exist_ok=True)
    with open(STATE_FILE, "w") as f:
        json.dump(state, f, indent=2)


# ---------------------------------------------------------------------------
# Log helpers
# ---------------------------------------------------------------------------

def load_logs() -> list:
    if LOGS_FILE.exists():
        with open(LOGS_FILE) as f:
            return json.load(f)
    return []


def append_log(entry: dict) -> None:
    LOGS_FILE.parent.mkdir(exist_ok=True)
    logs = load_logs()
    logs.append(entry)
    with open(LOGS_FILE, "w") as f:
        json.dump(logs, f, indent=2)
    print(
        f"[listener] Logged: {entry['member_name']} | "
        f"{entry['block_start'][11:16]} | "
        f"{entry['category']} ({entry['roi_rating']}) | "
        f"{entry['description'][:60]}",
        flush=True,
    )


# ---------------------------------------------------------------------------
# Block utilities
# ---------------------------------------------------------------------------

def get_block_start(dt: datetime) -> datetime:
    """Floor a datetime to the nearest BLOCK_MINUTES boundary in TZ."""
    local = dt.astimezone(TZ)
    snapped = (local.minute // BLOCK_MINUTES) * BLOCK_MINUTES
    return local.replace(minute=snapped, second=0, microsecond=0)


def is_in_working_hours(dt: datetime) -> bool:
    local = dt.astimezone(TZ)
    return WORKING_HOURS["start_hour"] <= local.hour < WORKING_HOURS["end_hour"]


def blocks_needing_miss_check(state: dict) -> list[str]:
    """
    Return block ISO strings that:
    1. Had at least one pinger ping (are in block_responses)
    2. Have ended + grace period has elapsed
    3. Have not yet been audited for misses
    """
    now = datetime.now(TZ)
    grace = timedelta(minutes=GRACE_MINUTES)
    block_dur = timedelta(minutes=BLOCK_MINUTES)
    pending = []
    for block_iso in state["block_responses"]:
        if block_iso in state["checked_blocks"]:
            continue
        block_start = datetime.fromisoformat(block_iso)
        if block_start.tzinfo is None:
            block_start = TZ.localize(block_start)
        deadline = block_start + block_dur + grace
        if now >= deadline:
            pending.append(block_iso)
    return pending


# ---------------------------------------------------------------------------
# Core processing
# ---------------------------------------------------------------------------

def process_message(msg: dict, state: dict, discord: DiscordAPI, openai_client: OpenAI) -> None:
    """Handle one Discord message from a team member."""
    user_id     = msg["author"]["id"]
    username    = TEAM_MEMBERS.get(user_id, msg["author"]["username"])
    content     = msg["content"].strip()
    message_id  = msg["id"]

    # Parse Discord timestamp (ISO 8601 with offset)
    msg_time = datetime.fromisoformat(msg["timestamp"])
    block_start = get_block_start(msg_time)
    block_end   = block_start + timedelta(minutes=BLOCK_MINUTES)
    block_iso   = block_start.isoformat()

    # Track who responded to this block
    state["block_responses"].setdefault(block_iso, [])
    if user_id not in state["block_responses"][block_iso]:
        state["block_responses"][block_iso].append(user_id)

    # ---- React with ✅ ----
    reacted = discord.add_reaction(CHANNEL_ID, message_id, CHECKMARK_EMOJI)
    if not reacted:
        print(f"[listener] Warning: failed to react to message {message_id}", flush=True)

    # ---- Carry-forward detection ----
    is_carry = content.lower() in CARRY_FORWARD
    last = state["last_entry_per_user"].get(user_id)

    if is_carry and last:
        description = last["description"]
        category    = last["category"]
        roi_rating  = last["roi_rating"]
        carry_forward = True
        print(f"[listener] Carry-forward for {username}: '{description}'", flush=True)
    else:
        description   = content
        classification = classify_activity(description, openai_client)
        category      = classification["category"]
        roi_rating    = classification["roi_rating"]
        carry_forward = False

    # ---- Build log entry ----
    entry = {
        "member_name":   username,
        "member_id":     user_id,
        "block_start":   block_start.isoformat(),
        "block_end":     block_end.isoformat(),
        "description":   description,
        "category":      category,
        "roi_rating":    roi_rating,
        "timestamp":     msg_time.isoformat(),
        "carry_forward": carry_forward,
        "message_id":    message_id,
    }
    append_log(entry)

    # Update last entry for this user (for future carry-forwards)
    state["last_entry_per_user"][user_id] = {
        "description": description,
        "category":    category,
        "roi_rating":  roi_rating,
    }


def mark_missed_blocks(state: dict) -> None:
    """Log wasted entries for team members who missed a block."""
    pending = blocks_needing_miss_check(state)
    if not pending:
        return

    block_dur = timedelta(minutes=BLOCK_MINUTES)

    for block_iso in pending:
        block_start = datetime.fromisoformat(block_iso)
        if block_start.tzinfo is None:
            block_start = TZ.localize(block_start)
        block_end   = block_start + block_dur
        responded   = set(state["block_responses"].get(block_iso, []))

        for user_id, username in TEAM_MEMBERS.items():
            if user_id in responded:
                continue
            # This member missed the block — log as wasted
            entry = {
                "member_name":   username,
                "member_id":     user_id,
                "block_start":   block_start.isoformat(),
                "block_end":     block_end.isoformat(),
                "description":   "No response logged",
                "category":      "wasted",
                "roi_rating":    "none",
                "timestamp":     block_end.isoformat(),
                "carry_forward": False,
                "message_id":    None,
                "auto_marked":   True,
            }
            append_log(entry)
            print(
                f"[listener] Missed block {block_iso[11:16]} — marked {username} as wasted",
                flush=True,
            )

        state["checked_blocks"].append(block_iso)

    # Prune old checked_blocks (keep last 100) to prevent unbounded growth
    state["checked_blocks"] = state["checked_blocks"][-100:]


# ---------------------------------------------------------------------------
# Main loop
# ---------------------------------------------------------------------------

def main() -> None:
    if not DISCORD_TOKEN:
        print("[listener] ERROR: DISCORD_BOT_TOKEN not set in .env", file=sys.stderr)
        sys.exit(1)
    if not OPENAI_API_KEY:
        print("[listener] ERROR: OPENAI_API_KEY not set in .env", file=sys.stderr)
        sys.exit(1)
    if not TEAM_MEMBERS:
        print("[listener] ERROR: No team_members defined in config.json", file=sys.stderr)
        sys.exit(1)

    discord        = DiscordAPI(DISCORD_TOKEN)
    openai_client  = OpenAI(api_key=OPENAI_API_KEY)
    state          = load_state()

    print(
        f"[listener] Started. Polling every {POLL_INTERVAL}s. "
        f"Tracking {len(TEAM_MEMBERS)} team member(s).",
        flush=True,
    )

    while True:
        try:
            # ---- Fetch new messages ----
            messages = discord.get_messages(
                CHANNEL_ID,
                after=state["last_message_id"],
                limit=100,
            )

            for msg in messages:
                state["last_message_id"] = msg["id"]

                # Skip bots
                if msg["author"].get("bot"):
                    continue

                user_id  = msg["author"]["id"]
                msg_time = datetime.fromisoformat(msg["timestamp"])

                # Skip messages outside working hours
                if not is_in_working_hours(msg_time):
                    continue

                # Skip messages from non-team members
                if user_id not in TEAM_MEMBERS:
                    continue

                process_message(msg, state, discord, openai_client)

            # ---- Check for missed blocks ----
            mark_missed_blocks(state)

            # ---- Persist state ----
            save_state(state)

        except requests.exceptions.RequestException as e:
            print(f"[listener] Network error: {e} — retrying in {POLL_INTERVAL}s", flush=True)
        except Exception as e:
            print(f"[listener] Unexpected error: {e}", flush=True)
            import traceback
            traceback.print_exc()

        time.sleep(POLL_INTERVAL)


if __name__ == "__main__":
    main()
