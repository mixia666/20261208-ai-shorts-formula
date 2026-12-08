#!/usr/bin/env python3
"""Best AI Shorts Formula - Lock Hook, Caption & Retention.

Writes one compact, repeatable formula (1-280 chars) to /output/entry.txt.
Deterministic, standard library only, no network, no randomness.
"""

import os

ENTRY = (
    "HOOK 0-2s: alarm 06:00, balance up; "
    "'My AI farmed overnight-how much?' "
    "CAPS: word-by-word, bold white, yellow $/verbs, low-third. "
    "BEATS: 0-6 alarm+balance; 6-15 02:00/03:30/05:00; "
    "15-22 failure; 22-30 balance; loop 'Tomorrow: repeat?' "
    "TOOLS: Runway, ElevenLabs, CapCut, 1080p30."
)


def main() -> None:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 280:
        raise SystemExit(f"entry must be 1-280 chars, got {len(text)}")
    for marker in ("HOOK", "CAPS", "BEATS", "TOOLS"):
        if marker not in text:
            raise SystemExit(f"entry is missing the {marker} lock")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"{len(text)} chars")
    print(text)


if __name__ == "__main__":
    main()
