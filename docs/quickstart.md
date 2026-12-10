# Quickstart — Get Flex AI running in 15 minutes

## 1. Fork & clone

```bash
git clone https://github.com/YOUR_USERNAME/flex-ai.git
cd flex-ai
```

## 2. Environment

```bash
cp .env.example .env
```

Fill in only what you need to start. Minimum viable:

- One AI key (Grok / xAI recommended, or Claude / OpenAI)
- One distribution channel (X API or Telegram bot token)

## 3. First content piece (manual)

```bash
python scripts/generate_daily.py --topic "one surprising insight about AI agents this week"
```

Review the output in `output/`, edit if needed, then post it yourself the first time.

## 4. Enable daily automation

Go to GitHub → Actions → "Daily Flex Loop" → Enable workflow.

It will run every day at a time you set (default 6 AM local or UTC). You can change the cron in `.github/workflows/daily.yml`.

## 5. Measure & iterate

After 7 days look at:

- Which posts got engagement
- Which topics people replied to
- What felt easy vs forced

Double down on the winners. Delete the rest.

---

That's it. The system is designed to be useful on day 1 and powerful by day 30.
