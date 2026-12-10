#!/usr/bin/env python3
"""
Flex AI Telegram Bot
https://t.me/AIflex2BOT

The personal leverage interface for the Flex AI system.
Delivers high-signal insights, explains the daily loop, and points people to the full system.
"""

import os
import logging
from datetime import datetime, timezone
from pathlib import Path

from telegram import Update, BotCommand
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes,
    MessageHandler,
    filters,
)

# Load .env if present
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
if not TOKEN:
    raise RuntimeError("TELEGRAM_BOT_TOKEN is not set. Put it in .env or environment.")

REPO_URL = "https://github.com/ram133/flex-ai"
BOT_USERNAME = "AIflex2BOT"


# ---------- Command handlers ----------

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    name = update.effective_user.first_name or "builder"
    text = (
        f"Welcome, {name}.\n\n"
        "I’m **Flex AI** — the interface for turning AI into real influence, "
        "income, and leverage.\n\n"
        "Most people use AI as a chatbot.\n"
        "This system turns it into a daily compounding engine.\n\n"
        "Commands:\n"
        "/daily  — today’s high-signal insight\n"
        "/loop   — the core leverage loop\n"
        "/repo   — full open-source system\n"
        "/help   — everything else\n\n"
        "Start with /daily."
    )
    await update.message.reply_text(text, parse_mode="Markdown")


async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    text = (
        "*Flex AI Bot Commands*\n\n"
        "/start  — welcome & orientation\n"
        "/daily  — get today’s high-signal insight\n"
        "/loop   — the research → create → distribute → convert loop\n"
        "/repo   — GitHub repository (full system)\n"
        "/about  — what this is and why it exists\n\n"
        "This bot is the front door. The real power is in the daily system "
        f"you can run yourself: {REPO_URL}"
    )
    await update.message.reply_text(text, parse_mode="Markdown")


async def about(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    text = (
        "*Why Flex AI exists*\n\n"
        "In late 2026 the highest-ROI use of AI is no longer asking questions. "
        "It is running persistent systems that create, distribute, and convert "
        "attention into money and options every day.\n\n"
        "This bot + the open-source repo give you the loop.\n\n"
        "Speed over perfection. Own distribution. Let leverage compound."
    )
    await update.message.reply_text(text, parse_mode="Markdown")


async def loop_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    text = (
        "*The Flex AI Leverage Loop*\n\n"
        "```\n"
        "Research / Signal\n"
        "        ↓\n"
        "Create High-Value Asset\n"
        "        ↓\n"
        "Distribute\n"
        "        ↓\n"
        "Capture\n"
        "        ↓\n"
        "Convert\n"
        "        ↓\n"
        "Compound\n"
        "```\n\n"
        "Run this daily. Most people only do the first step. "
        "The ones who close the loop win."
    )
    await update.message.reply_text(text, parse_mode="Markdown")


async def repo(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    text = (
        f"Full open-source system:\n{REPO_URL}\n\n"
        "Fork it. Run the daily loop. Own your distribution."
    )
    await update.message.reply_text(text)


async def daily(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Serve today’s insight. Later this can pull from generated output or live model."""
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")

    # Try to load a generated file first
    output_dir = Path("output")
    candidate = output_dir / f"{today}-insight.md"
    if candidate.exists():
        content = candidate.read_text(encoding="utf-8")
        # Keep it reasonably short for Telegram
        if len(content) > 3500:
            content = content[:3400] + "\n\n…(full version in the repo)"
        await update.message.reply_text(content)
        return

    # Fallback high-signal static insight (replace with live generation later)
    fallback = (
        f"*Daily Flex — {today}*\n\n"
        "**Core insight**\n"
        "The people gaining real power with AI right now are not the ones "
        "with the best prompts. They are the ones who turned AI into a "
        "daily distribution system.\n\n"
        "**Why it matters**\n"
        "Models improve every month. Attention and trust do not. "
        "Whoever owns consistent high-signal output owns the compounding.\n\n"
        "**Apply today**\n"
        "1. Pick one niche signal\n"
        "2. Create one sharp asset (post, short, note)\n"
        "3. Publish it before the day ends\n"
        "4. Note what landed\n\n"
        "That is the entire game. Everything else is decoration.\n\n"
        f"Full system → {REPO_URL}"
    )
    await update.message.reply_text(fallback, parse_mode="Markdown")


async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Friendly fallback for free text."""
    await update.message.reply_text(
        "I work best with commands right now.\n"
        "Try /daily for today’s insight or /help for the full list."
    )


async def error_handler(update: object, context: ContextTypes.DEFAULT_TYPE) -> None:
    logger.error("Exception while handling an update:", exc_info=context.error)


# ---------- Setup ----------

async def post_init(application: Application) -> None:
    """Set bot commands so they appear in the Telegram UI."""
    commands = [
        BotCommand("start", "Welcome & orientation"),
        BotCommand("daily", "Today’s high-signal insight"),
        BotCommand("loop", "The core leverage loop"),
        BotCommand("repo", "Full open-source system"),
        BotCommand("about", "Why this exists"),
        BotCommand("help", "All commands"),
    ]
    await application.bot.set_my_commands(commands)
    logger.info("Bot commands registered.")


def main() -> None:
    application = (
        Application.builder()
        .token(TOKEN)
        .post_init(post_init)
        .build()
    )

    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_cmd))
    application.add_handler(CommandHandler("about", about))
    application.add_handler(CommandHandler("loop", loop_cmd))
    application.add_handler(CommandHandler("repo", repo))
    application.add_handler(CommandHandler("daily", daily))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo))
    application.add_error_handler(error_handler)

    logger.info("Flex AI bot starting…")
    application.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
