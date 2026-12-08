#!/usr/bin/env python3
"""Best AI Shorts Formula - Lock Hook, Caption & Retention.

Writes one compact, repeatable formula (<=280 chars) for AI Shorts
to /output/entry.txt. Deterministic, stdlib only.
"""
import os

ENTRY = (
    "60s HOOK 0-2s: alarm 06:00, wallet up; 'My AI farmed while I slept"
    "\u2014how much?' CAP: word-by-word bold white low-center; $/times "
    "yellow=proof. BEATS: 02:00,03:30,05:00 1 line ea; 20s glitch "
    "re-hook; 26s balance+Q tomorrow. TOOLS: GPT, TTS 1.0x, CapCut "
    "caps, 9:16 30fps. LOCKS daily."
)


def main():
    assert 1 <= len(ENTRY) <= 280, "entry must be 1-280 chars, got %d" % len(ENTRY)
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print("wrote %d chars to /output/entry.txt" % len(ENTRY))


if __name__ == "__main__":
    main()
