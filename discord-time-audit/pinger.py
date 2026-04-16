#!/usr/bin/env python3
"""
Pinger Bot — sends a timed check-in prompt to Discord every 15-minute block.
Run via cron every 15 minutes during working hours.

Cron example (every 15 min, all day — the script handles the working hours check):
*/15 * * * * /path/to/venv/bin/python /path/to/discord-time-audit/pinger.py >> /path/to/discord-time-audit/data/pinger.log 2>&1
"""

import json
import os
import sys
import time
from datetime import datetime
from pathlib import Path

import pytz
import requests
from dotenv import load_dotenv

# ---------------------------------------------------------------------------
# Setup
# ---------------------------------------------------------------------------

BASE_DIR = Path(__file__).parent
load_dotenv(BASE_DIR / ".env")

with open(BASE_DIR / "config.json") as f:
    config = json.load(f)

DISCORD_TOKEN   = os.getenv("DISCORD_BOT_TOKEN")
CHANNEL_ID      = config["channel_id"]
BLOCK_MINUTES   = config["block_duration_minutes"]
WORKING_HOURS   = config["working_hours"]
TZ              = pytz.timezone(WORKING_HOURS["timezone"])
STATE_FILE      = BASE_DIR / "data" / "pinger_state.json"
DISCORD_API     = "https://discord.com/api/v10"

# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def load_state() -> dict:
    if STATE_FILE.exists():
        with open(STATE_FILE) as f:
            return json.load(f)
    return {"last_block": None}


def save_state(state: dict) -> None:
    STATE_FILE.parent.mkdir(exist_ok=True)
    with open(STATE_FILE, "w") as f:
        json.dump(state, f, indent=2)


def get_current_block() -> datetime:
    """Return the start of the current BLOCK_MINUTES block in local TZ."""
    now = datetime.now(TZ)
    snapped_minute = (now.minute // BLOCK_MINUTES) * BLOCK_MINUTES
    return now.replace(minute=snapped_minute, second=0, microsecond=0)


def is_working_hours() -> bool:
    now = datetime.now(TZ)
    return WORKING_HOURS["start_hour"] <= now.hour < WORKING_HOURS["end_hour"]


def discord_post(endpoint: str, payload: dict) -> dict:
    """POST to Discord REST API with automatic rate-limit retry."""
    url = f"{DISCORD_API}{endpoint}"
    headers = {
        "Authorization": f"Bot {DISCORD_TOKEN}",
        "Content-Type": "application/json",
    }
    while True:
        resp = requests.post(url, headers=headers, json=payload, timeout=10)
        if resp.status_code == 429:
            body = resp.json()
            retry_after = float(body.get("retry_after", 1))
            is_global = body.get("global", False)
            print(
                f"[pinger] Rate limited {'(global) ' if is_global else ''}"
                f"— retrying in {retry_after:.1f}s",
                flush=True,
            )
            time.sleep(retry_after + 0.1)
            continue
        resp.raise_for_status()
        return resp.json()


def send_ping(block_start: datetime) -> dict:
    time_str = block_start.strftime("%-I:%M %p")  # e.g. "9:00 AM"
    content = f"@everyone ⏰ **{time_str}** — What are you working on?"
    return discord_post(
        f"/channels/{CHANNEL_ID}/messages",
        {
            "content": content,
            "allowed_mentions": {"parse": ["everyone"]},
        },
    )


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main() -> None:
    if not DISCORD_TOKEN:
        print("[pinger] ERROR: DISCORD_BOT_TOKEN not set in .env", file=sys.stderr)
        sys.exit(1)

    if not is_working_hours():
        now_local = datetime.now(TZ).strftime("%H:%M %Z")
        print(f"[pinger] Outside working hours ({now_local}). Skipping.", flush=True)
        sys.exit(0)

    block_start = get_current_block()
    block_key   = block_start.isoformat()

    state = load_state()
    if state.get("last_block") == block_key:
        print(f"[pinger] Block {block_key} already pinged. Skipping.", flush=True)
        sys.exit(0)

    print(f"[pinger] Sending ping for block {block_key}...", flush=True)
    result = send_ping(block_start)
    print(f"[pinger] Sent — message ID {result['id']}", flush=True)

    state["last_block"] = block_key
    save_state(state)


if __name__ == "__main__":
    main()
