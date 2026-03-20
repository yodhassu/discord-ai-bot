# discord-ai-bot

A Discord bot that talks like an actual friend — no AI slop, no greetings, just chill gen z vibes powered by Claude.

## Setup

### 1. Clone the repo
```bash
git clone https://github.com/yourusername/discord-ai-bot.git
cd discord-ai-bot
```

### 2. Create a virtual environment
```bash
python -m venv venv

# Activate it:
source venv/bin/activate        # Mac/Linux
venv\Scripts\activate           # Windows
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Set up environment variables
```bash
cp .env.example .env
```
Open `.env` and fill in your keys:
- `DISCORD_TOKEN` → from [Discord Developer Portal](https://discord.com/developers/applications) under Bot tab
- `ANTHROPIC_API_KEY` → from [Anthropic Console](https://console.anthropic.com)

### 5. Discord Bot Settings
In the [Discord Developer Portal](https://discord.com/developers/applications):
- **Bot tab** → enable `MESSAGE CONTENT INTENT`
- **OAuth2 → URL Generator** → scopes: `bot` → permissions: `Send Messages`, `Read Message History`
- Use the generated URL to invite the bot to your server

### 6. Run
```bash
python bot.py
```

## Usage

Just @mention the bot in any channel:
```
@YourBot what is machine learning
```

## Stack
- [discord.py](https://discordpy.readthedocs.io/)
- [Anthropic Python SDK](https://github.com/anthropic-ai/anthropic-sdk-python)
- [python-dotenv](https://github.com/theskumar/python-dotenv)
