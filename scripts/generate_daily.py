#!/usr/bin/env python3
"""
Flex AI — Daily content generator (starter)

Replace the placeholder logic with real API calls to Grok / Claude / etc.
This is intentionally minimal so you can own and improve it.
"""

import os
import argparse
from datetime import datetime
from pathlib import Path

OUTPUT_DIR = Path("output")
OUTPUT_DIR.mkdir(exist_ok=True)

def load_prompt(topic: str) -> str:
    prompt_path = Path("prompts/daily_insight.md")
    template = prompt_path.read_text()
    return template.replace("{{TOPIC_OR_SIGNAL}}", topic)

def generate(topic: str) -> str:
    prompt = load_prompt(topic)
    # TODO: Call your preferred model here
    # Example for xAI / Grok:
    # from xai_sdk or openai-compatible client
    # response = client.chat.completions.create(...)
    return f"""# Generated content for: {topic}

(Replace this stub with a real model call.)

Prompt that would be sent:\n\n{prompt[:500]}...
"""

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--topic", default="one high-leverage insight about building with AI agents right now")
    args = parser.parse_args()

    content = generate(args.topic)
    date_str = datetime.utcnow().strftime("%Y-%m-%d")
    out_file = OUTPUT_DIR / f"{date_str}-insight.md"
    out_file.write_text(content)
    print(f"Wrote {out_file}")

if __name__ == "__main__":
    main()
