# Flex AI Telegram Bot

**Live bot:** [t.me/AIflex2BOT](https://t.me/AIflex2BOT)

This is the public-facing interface for the Flex AI system.

## What it does right now

- `/start` — Welcome + positioning
- `/daily` — Today’s high-signal insight
- `/loop` — The core leverage loop explained
- `/repo` — Link to the full open-source system
- `/about` — Philosophy
- `/help` — Command list

## Running the bot yourself

1. Put your token in `.env`:

```bash
TELEGRAM_BOT_TOKEN=your_token_here
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Start it:

```bash
python bots/flex_bot.py
```

The bot will register its commands automatically so they appear in the Telegram menu.

## Security note

**Never commit the real token.**  
If the token was ever pasted in a chat, regenerate it with BotFather (`/revoke`) and update your secrets.

For production, run it on a small VPS, Railway, Render, or a always-on machine and store the token as an environment secret.

## Next upgrades (easy)

- Pull live content from `output/` or a model call inside `/daily`
- Add a simple subscribe list for daily pushes
- Let users request a custom insight with a topic
- Broadcast from the GitHub Action when new content is generated
