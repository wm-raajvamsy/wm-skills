#!/usr/bin/env python3
"""WaveMaker Generation Agent — CLI entry point.

Runs an interactive prompt loop that feeds requests to the Claude
provider's agentic tool-calling loop.
"""

import os
import sys
import time

from dotenv import load_dotenv

load_dotenv()

import provider_claude
import provider_gemini
from shared import (
    OUTPUT_DIR,
    PROVIDER_CLAUDE,
    PROVIDER_GEMINI,
    build_system_prompt,
    collect_image_paths,
    load_rules,
    load_skill_index,
    print_stats,
    prompt_input,
)


def main() -> None:
    provider_name = os.getenv("PROVIDER", "claude").lower()

    if provider_name == "gemini":
        if not os.getenv("GEMINI_API_KEY"):
            print("Error: GEMINI_API_KEY is not set. Add it to .env")
            sys.exit(1)
        provider = provider_gemini
        current_cfg = PROVIDER_GEMINI
    else:
        if not os.getenv("ANTHROPIC_API_KEY"):
            print("Error: ANTHROPIC_API_KEY is not set. Add it to .env")
            sys.exit(1)
        provider = provider_claude
        current_cfg = PROVIDER_CLAUDE

    OUTPUT_DIR.mkdir(exist_ok=True)

    rules = load_rules()
    skills = load_skill_index()
    system = build_system_prompt(rules, skills)

    print()
    print("WaveMaker Generation Agent")
    print("=" * 50)
    print(f"  Provider : {current_cfg['label']}")
    print(f"  Model    : {current_cfg['model']}")
    print(f"  Skills   : {', '.join(skills)}")
    print(f"  Output   : {OUTPUT_DIR}")
    print()
    print("Each turn asks for a prompt and optional images separately.")
    print("  Prompt : type text, OR give a path to a .txt file (e.g. prompt.txt)")
    print("  Images : paste path(s) one per line, empty line to skip/finish")
    print("  quit   : exit at any prompt")
    print()

    while True:
        try:
            text = prompt_input("Prompt (text or path to .txt)")
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break

        if not text:
            continue
        if text.lower() in ("quit", "exit", "q"):
            break

        image_paths = collect_image_paths()

        print()
        if image_paths:
            print(f"  Sending prompt ({len(text)} chars) + {len(image_paths)} image(s)…")
        else:
            print(f"  Sending prompt ({len(text)} chars)…")
        print()

        t_start = time.time()

        try:
            stats = provider.run(system, skills, text, image_paths, current_cfg)
        except KeyboardInterrupt:
            print("\n  Interrupted.")
            continue
        except Exception:
            import traceback
            traceback.print_exc()
            continue

        print_stats(stats, current_cfg["pricing"], time.time() - t_start)


if __name__ == "__main__":
    main()
