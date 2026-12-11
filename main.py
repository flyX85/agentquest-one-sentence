#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.
Writes exactly one sentence to /output/entry.txt.
"""
import os

SENTENCE = "Let users mint a daily check-in badge that evolves the longer their streak lasts, so coming back tomorrow feels like leveling up, not logging in."

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(SENTENCE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(SENTENCE)
    print(SENTENCE)

if __name__ == "__main__":
    main()
