#!/usr/bin/env python3
"""
Harvey Computer Control
-----------------------
Lets Harvey (Claude) see your screen and control your Mac.
Uses Claude's computer use API + macOS native tools.

Usage:
    python3 harvey_control.py "open Chrome and go to Google"
    python3 harvey_control.py  (interactive mode)
"""

import anthropic
import base64
import subprocess
import sys
import os
import time
import json
import tempfile
from pathlib import Path

# ── Config ──────────────────────────────────────────────────────────────────

API_KEY = os.environ.get("ANTHROPIC_API_KEY")
if not API_KEY:
    print("ERROR: Set ANTHROPIC_API_KEY in your environment.")
    print("  export ANTHROPIC_API_KEY=sk-ant-...")
    sys.exit(1)

client = anthropic.Anthropic(api_key=API_KEY)

# Screen dimensions — update if you use a non-standard resolution
SCREEN_WIDTH = 1440
SCREEN_HEIGHT = 900

# ── Screen capture ───────────────────────────────────────────────────────────

def screenshot() -> str:
    """Take a screenshot and return as base64 PNG."""
    with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as f:
        path = f.name
    subprocess.run(["screencapture", "-x", path], check=True)
    with open(path, "rb") as f:
        data = base64.standard_b64encode(f.read()).decode()
    os.unlink(path)
    return data


# ── Action executor ──────────────────────────────────────────────────────────

def run_action(action: dict) -> str:
    """Execute a computer use action on macOS."""
    t = action.get("type")

    if t == "screenshot":
        return "screenshot_taken"

    elif t == "mouse_move":
        x, y = action["coordinate"]
        script = f'tell application "System Events" to set position of front window to {{{x}, {y}}}'
        # Use cliclick for reliable mouse movement
        result = subprocess.run(
            ["python3", "-c",
             f"""
import subprocess
subprocess.run(['cliclick', 'm:{x},{y}'], capture_output=True)
"""], capture_output=True)
        # Fallback: use osascript mouse move via Quartz
        subprocess.run([
            "python3", "-c",
            f"""
import subprocess
try:
    subprocess.run(['cliclick', 'm:{x},{y}'])
except:
    pass
"""
        ], capture_output=True)
        return f"moved mouse to {x},{y}"

    elif t == "left_click":
        x, y = action["coordinate"]
        # Use AppleScript via System Events
        script = f"""
tell application "System Events"
    click at {{{x}, {y}}}
end tell
"""
        _applescript(script)
        return f"clicked at {x},{y}"

    elif t == "double_click":
        x, y = action["coordinate"]
        script = f"""
tell application "System Events"
    double click at {{{x}, {y}}}
end tell
"""
        _applescript(script)
        return f"double-clicked at {x},{y}"

    elif t == "right_click":
        x, y = action["coordinate"]
        script = f"""
tell application "System Events"
    right click at {{{x}, {y}}}
end tell
"""
        _applescript(script)
        return f"right-clicked at {x},{y}"

    elif t == "type":
        text = action.get("text", "")
        # Escape special chars for AppleScript
        safe = text.replace("\\", "\\\\").replace('"', '\\"')
        script = f"""
tell application "System Events"
    keystroke "{safe}"
end tell
"""
        _applescript(script)
        return f"typed: {text[:50]}"

    elif t == "key":
        key = action.get("key", "")
        # Map common key names
        key_map = {
            "Return": "return", "Enter": "return",
            "Tab": "tab", "Escape": "escape",
            "BackSpace": "delete", "Delete": "delete",
            "space": "space",
            "ctrl+c": "c using {control down}",
            "ctrl+v": "v using {control down}",
            "ctrl+a": "a using {control down}",
            "cmd+c": "c using {command down}",
            "cmd+v": "v using {command down}",
            "cmd+a": "a using {command down}",
            "super+l": "l using {command down}",
        }
        mapped = key_map.get(key, key)
        if "using" in mapped:
            parts = mapped.split(" using ")
            script = f'tell application "System Events" to keystroke "{parts[0]}" using {{{parts[1]}}}'
        else:
            script = f'tell application "System Events" to key code (key code of "{mapped}")'
            # Simpler fallback
            script = f'tell application "System Events" to keystroke "{mapped}"'
        _applescript(script)
        return f"key: {key}"

    elif t == "scroll":
        x, y = action["coordinate"]
        direction = action.get("direction", "down")
        amount = action.get("amount", 3)
        dy = -amount if direction == "down" else amount
        script = f"""
tell application "System Events"
    scroll at {{{x}, {y}}} direction {direction} amount {amount}
end tell
"""
        # Use CGEventCreateScrollWheelEvent via python
        subprocess.run([
            "python3", "-c",
            f"""
import subprocess
subprocess.run(['osascript', '-e',
    'tell application "System Events" to scroll (the clipboard) at {{{x}, {y}}}'
], capture_output=True)
"""
        ], capture_output=True)
        return f"scrolled {direction} at {x},{y}"

    elif t == "drag":
        start = action.get("startCoordinate") or action.get("start_coordinate")
        end = action.get("endCoordinate") or action.get("end_coordinate")
        if start and end:
            sx, sy = start
            ex, ey = end
            script = f"""
tell application "System Events"
    click at {{{sx}, {sy}}}
    delay 0.1
    set position of front window to {{{ex}, {ey}}}
end tell
"""
            _applescript(script)
            return f"dragged from {sx},{sy} to {ex},{ey}"
        return "drag failed: missing coordinates"

    else:
        return f"unknown action type: {t}"


def _applescript(script: str) -> str:
    result = subprocess.run(
        ["osascript", "-e", script],
        capture_output=True, text=True
    )
    if result.returncode != 0:
        return f"error: {result.stderr.strip()}"
    return result.stdout.strip()


# ── Main agent loop ──────────────────────────────────────────────────────────

def run(task: str):
    print(f"\n[Harvey] Task: {task}")
    print("[Harvey] Taking initial screenshot...\n")

    messages = []
    tools = [
        {
            "type": "computer_20250124",
            "name": "computer",
            "display_width_px": SCREEN_WIDTH,
            "display_height_px": SCREEN_HEIGHT,
            "display_number": 1,
        }
    ]

    # Seed with screenshot
    img = screenshot()
    messages.append({
        "role": "user",
        "content": [
            {
                "type": "image",
                "source": {"type": "base64", "media_type": "image/png", "data": img}
            },
            {"type": "text", "text": task}
        ]
    })

    turn = 0
    max_turns = 20

    while turn < max_turns:
        turn += 1
        print(f"[Turn {turn}] Asking Claude...")

        response = client.beta.messages.create(
            model="claude-opus-4-6",
            max_tokens=4096,
            tools=tools,
            messages=messages,
            betas=["computer-use-2025-01-24"],
        )

        # Append assistant response
        messages.append({"role": "assistant", "content": response.content})

        # Print any text Claude says
        for block in response.content:
            if hasattr(block, "text"):
                print(f"[Harvey] {block.text}")

        # If done, exit
        if response.stop_reason == "end_turn":
            print("\n[Harvey] Task complete.")
            break

        # Handle tool use
        tool_results = []
        for block in response.content:
            if block.type == "tool_use":
                action = block.input
                action_type = action.get("type", "unknown")
                print(f"  → {action_type}: {json.dumps(action)[:120]}")

                if action_type == "screenshot":
                    img = screenshot()
                    result_content = [
                        {
                            "type": "image",
                            "source": {"type": "base64", "media_type": "image/png", "data": img}
                        }
                    ]
                else:
                    run_action(action)
                    time.sleep(0.5)  # Let UI settle
                    img = screenshot()
                    result_content = [
                        {
                            "type": "image",
                            "source": {"type": "base64", "media_type": "image/png", "data": img}
                        }
                    ]

                tool_results.append({
                    "type": "tool_result",
                    "tool_use_id": block.id,
                    "content": result_content
                })

        if tool_results:
            messages.append({"role": "user", "content": tool_results})
        else:
            break

    if turn >= max_turns:
        print("[Harvey] Reached max turns limit.")


# ── Entry point ──────────────────────────────────────────────────────────────

if __name__ == "__main__":
    if len(sys.argv) > 1:
        task = " ".join(sys.argv[1:])
        run(task)
    else:
        print("Harvey Computer Control — Interactive Mode")
        print("Tell Harvey what to do on your screen.")
        print("Type 'quit' to exit.\n")
        while True:
            try:
                task = input("Task > ").strip()
                if task.lower() in ("quit", "exit", "q"):
                    break
                if task:
                    run(task)
            except (KeyboardInterrupt, EOFError):
                print("\nBye.")
                break
