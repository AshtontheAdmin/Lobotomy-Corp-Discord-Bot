# 🏢 Lobotomy Corp Discord Bot

A Lobotomy Corporation-themed Discord bot for your Twitch community server.

---

## Commands

### 🔬 Minigame — Abnormality Management
| Command | Description |
|---|---|
| `!assign` | Get a random abnormality to manage |
| `!assign <id>` | Assign a specific one (e.g. `!assign big_bird`) |
| `!work` | Send your agent to work on your abnormality |
| `!suppress` | Trigger a breach/suppression event (flavour) |
| `!facility` | View your stats and assigned abnormality |
| `!abnormalities` | List all available abnormalities |
| `!leaderboard` | Top energy collectors in the facility |

### 🛡️ Moderation
| Command | Permission |
|---|---|
| `!kick @user [reason]` | Kick Members |
| `!ban @user [reason]` | Ban Members |
| `!unban username#0000` | Ban Members |
| `!mute @user [minutes] [reason]` | Moderate Members |
| `!unmute @user` | Moderate Members |
| `!purge [amount]` | Manage Messages |

### 🎲 Fun
| Command | Description |
|---|---|
| `!quote` | Random facility lore quote |
| `!risklevel [LEVEL]` | Explain a risk level (ZAYIN/TETH/HE/WAW/ALEPH) |
| `!roll [NdN]` | Roll dice (e.g. `!roll 2d20`) |
| `!8ball <question>` | Ask the facility oracle |
| `!ping` | Check bot latency |
| `!serverinfo` | Server stats |
| `!roleinfo @role` | Role info |

---

## Setup

### 1. Create your bot on Discord
1. Go to https://discord.com/developers/applications
2. Click **New Application** → name it
3. Go to **Bot** → click **Add Bot**
4. Under **Privileged Gateway Intents**, enable:
   - **Server Members Intent**
   - **Message Content Intent**
5. Copy your **Token** (keep this secret!)
6. Go to **OAuth2 → URL Generator**:
   - Scopes: `bot`
   - Permissions: `Administrator` (or select individual ones)
7. Open the generated URL to invite the bot to your server

### 2. Run locally (for testing)
```bash
git clone <your-repo>
cd lobcorp-bot
pip install -r requirements.txt
cp .env.example .env
# Edit .env and paste your token
python bot.py
```

### 3. Host on Railway (free, no PC needed)
1. Push this project to a **GitHub repository**
2. Go to https://railway.app and sign up (free tier works!)
3. Click **New Project → Deploy from GitHub Repo**
4. Select your repo
5. Go to **Variables** and add:
   - `DISCORD_TOKEN` = your bot token
6. Railway will auto-deploy. Your bot stays online 24/7!

> ⚠️ **Never share your `.env` file or commit it to GitHub.** The `.gitignore` protects you, but double-check.

---

## Adding More Abnormalities

Open `data/abnormalities.py` and add a new entry to `ABNORMALITIES`:

```python
"your_key": {
    "name": "Display Name",
    "risk": "HE",            # ZAYIN / TETH / HE / WAW / ALEPH
    "emoji": "🌀",
    "description": "A short description.",
    "work_flavor": [
        "Flavor text 1.",
        "Flavor text 2.",
    ],
    "breach_flavor": "What happens when it escapes.",
    "suppress_flavor": "How it gets contained.",
},
```

---

## File Structure
```
lobcorp-bot/
├── bot.py                  # Entry point
├── requirements.txt
├── Procfile                # For Railway
├── .env.example
├── .gitignore
├── cogs/
│   ├── abnormalities.py    # Minigame commands
│   ├── moderation.py       # Mod commands
│   └── fun.py              # Fun commands
└── data/
    ├── abnormalities.py    # Abnormality data & game logic
    └── storage.py          # Player data (JSON)
```
