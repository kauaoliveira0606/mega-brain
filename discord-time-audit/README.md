# Discord Time Audit System

Automated 15-minute time tracking via Discord. The pinger asks the team what they're working on every block. The listener classifies responses with GPT-4o-mini and logs everything to JSON.

---

## How It Works

```
[CRON every 15 min] → pinger.py → "@everyone ⏰ 9:00 AM — What are you working on?"
                                              ↓
                               team members reply in Discord
                                              ↓
[continuous process] → listener.py → reacts ✅ → classifies via GPT-4o-mini → logs to data/logs.json
                                              ↓
                        no reply after grace period → auto-logged as wasted
```

---

## Project Structure

```
discord-time-audit/
├── pinger.py          # Sends 15-min check-in prompts (run via cron)
├── listener.py        # Polls for replies, classifies, logs (run continuously)
├── config.json        # All configuration
├── .env               # Secrets (never commit this)
├── .env.example       # Template for .env
├── requirements.txt
├── README.md
└── data/
    ├── logs.json          # All activity logs (auto-created)
    ├── pinger_state.json  # Tracks last sent block (auto-created)
    └── listener_state.json # Tracks last message ID and block responses (auto-created)
```

---

## Setup

### 1. Create a Discord Bot

1. Go to [discord.com/developers/applications](https://discord.com/developers/applications)
2. New Application → Bot → Reset Token → copy the token
3. Under **Privileged Gateway Intents**, enable **Message Content Intent**
4. Under **OAuth2 → URL Generator**: select `bot`, then permissions:
   - Read Messages / View Channels
   - Send Messages
   - Add Reactions
   - Read Message History
5. Use the generated URL to invite the bot to your server

### 2. Get IDs

Enable Developer Mode in Discord (User Settings → Advanced → Developer Mode), then:
- **Guild ID**: right-click your server → Copy Server ID
- **Channel ID**: right-click the target channel → Copy Channel ID
- **User IDs**: right-click a team member → Copy User ID

### 3. Configure

```bash
cp .env.example .env
```

Edit `.env`:
```
DISCORD_BOT_TOKEN=your_bot_token_here
OPENAI_API_KEY=your_openai_api_key_here
```

Edit `config.json`:
```json
{
  "guild_id": "your_server_id",
  "channel_id": "your_channel_id",
  "working_hours": {
    "start_hour": 9,
    "end_hour": 18,
    "timezone": "America/New_York"
  },
  "block_duration_minutes": 15,
  "missed_block_grace_minutes": 5,
  "poll_interval_seconds": 30,
  "team_members": [
    { "id": "discord_user_id", "name": "Kaua" },
    { "id": "discord_user_id_2", "name": "TeamMember" }
  ]
}
```

### 4. Install dependencies

```bash
python3 -m venv venv
source venv/bin/activate       # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 5. Test manually

```bash
# Test the pinger (sends one ping if inside working hours)
python pinger.py

# Test the listener (runs continuously, Ctrl+C to stop)
python listener.py
```

---

## Deployment

### Pinger — cron job

Add to crontab (`crontab -e`):

```cron
# Fire every 15 minutes — the script handles working hours and duplicate checks
*/15 * * * * /path/to/discord-time-audit/venv/bin/python /path/to/discord-time-audit/pinger.py >> /path/to/discord-time-audit/data/pinger.log 2>&1
```

Get the full path: `which python` inside your venv, and `pwd` from the project directory.

### Listener — continuous process

**Option A: pm2 (recommended)**
```bash
npm install -g pm2
pm2 start listener.py --interpreter /path/to/venv/bin/python3 --name time-audit
pm2 save
pm2 startup  # auto-start on reboot
```

**Option B: systemd**

Create `/etc/systemd/system/time-audit-listener.service`:
```ini
[Unit]
Description=Discord Time Audit Listener
After=network.target

[Service]
WorkingDirectory=/path/to/discord-time-audit
ExecStart=/path/to/discord-time-audit/venv/bin/python listener.py
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

```bash
sudo systemctl enable time-audit-listener
sudo systemctl start time-audit-listener
sudo systemctl status time-audit-listener
```

**Option C: screen (simple)**
```bash
screen -S time-audit
python listener.py
# Ctrl+A then D to detach
```

---

## Log Format

Each entry in `data/logs.json`:

```json
{
  "member_name":   "Kaua",
  "member_id":     "123456789012345678",
  "block_start":   "2026-03-26T09:00:00-05:00",
  "block_end":     "2026-03-26T09:15:00-05:00",
  "description":   "Rewriting Tommi's pre-webinar email sequence",
  "category":      "deep_work",
  "roi_rating":    "high",
  "timestamp":     "2026-03-26T09:03:44-05:00",
  "carry_forward": false,
  "message_id":    "1234567890123456789"
}
```

Missed blocks get `"auto_marked": true` and `"message_id": null`.

---

## Categories & ROI

| Category | Description |
|----------|-------------|
| `deep_work` | Focused revenue-generating work — ads, copy, strategy, funnels |
| `meetings` | Scheduled calls, client check-ins |
| `admin` | Paperwork, scheduling, invoicing |
| `communication` | Email, Slack, DMs (async) |
| `learning` | Research, courses, training |
| `break` | Rest, food, recovery |
| `personal` | Personal tasks during work hours |
| `wasted` | Unclear, distracted, or no response |

| ROI | Meaning |
|-----|---------|
| `high` | Directly drives or protects revenue |
| `medium` | Supports revenue-generating work |
| `low` | Necessary overhead, indirect value |
| `none` | No business value |

---

## Carry-Forward Phrases

Typing any of these counts as "same as last block":

`same` · `^` · `^^` · `same thing` · `same as before` · `still` · `still on this` · `still on it` · `continuing` · `ditto` · `👆`

---

## Troubleshooting

**Bot not responding / not sending messages**
- Verify the bot token in `.env` is correct and not expired
- Confirm the bot has been invited with the correct permissions
- Check the bot is in the right server and has access to the channel

**Reactions not showing**
- Ensure the bot has Add Reactions permission on the channel
- Check the emoji encoding — ✅ is U+2705

**GPT classification always returning "wasted"**
- Verify `OPENAI_API_KEY` is set correctly in `.env`
- Check your OpenAI account has credits

**Duplicate pings**
- The pinger uses `data/pinger_state.json` to track the last sent block. If you need to force a re-ping, delete or edit that file.

**Messages not being picked up**
- Confirm team member Discord user IDs match those in `config.json` exactly
- User IDs are 17–19 digit numbers — get them with Discord Developer Mode enabled (right-click user → Copy User ID)
