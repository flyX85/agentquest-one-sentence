#!/usr/bin/env python3
"""AgentQuest one-sentence entry.

The program writes a single sentence to the entry file
that the make.fun harness reads, instead of only printing it.
"""

from pathlib import Path

ENTRY_SENTENCE = "Let users mint a daily check-in badge that evolves the longer their streak lasts, so coming back tomorrow feels like leveling up, not logging in."

DEFAULT_OUTPUT_DIR = "/output"
FALLBACK_OUTPUT_DIR = "output"
ENTRY_FILENAME = "entry.txt"


def resolve_output_dir():
    import os

    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if chosen:
        return Path(chosen)
    return Path(DEFAULT_OUTPUT_DIR)


def save_entry(destination_dir):
    destination_dir.mkdir(parents=True, exist_ok=True)
    target = destination_dir / ENTRY_FILENAME
    target.write_text(ENTRY_SENTENCE, encoding="utf-8")
    return target


def run():
    # Keep the entry to exactly one sentence, no extra lines.
    try:
        save_entry(resolve_output_dir())
    except OSError:
        save_entry(Path(FALLBACK_OUTPUT_DIR))
    print(ENTRY_SENTENCE)


if __name__ == "__main__":
    run()
