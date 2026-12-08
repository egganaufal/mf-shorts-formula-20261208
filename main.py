#!/usr/bin/env python3
"""Best AI Shorts Formula — Lock Hook, Caption & Retention.

make.fun bounty: u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703

Writes the formula text to <OUTPUT_DIR>/entry.txt (default /output;
override the directory with the OUTPUT_DIR environment variable). The path
is absolute, resolved from root, not from the working directory. Standard
library only, deterministic: the same bytes on every run. The entry text
is 279 characters, inside the kit gate of 1-280 UTF-8 characters.

The formula is built from named parts, one per lock of the system, so each
part can be tuned on its own without touching the others:
  HOOK  — the first-two-seconds template (alarm close-up, on-screen line,
          spoken line, open loop).
  CAPS  — the caption system (word-by-word, white with black stroke, lower
          third, money/numbers in yellow).
  MAP   — the second-by-second retention beat map for the 30-second example
          Short (alarm + balance, the agent's 02:00 swap, 03:30 claim and
          05:00 stake, the one failure, payoff plus the loop question).
  TOOLS — the tool chain (script, voice, captions/cut, 9:16 vertical).
  NEXT  — series carry-over (same hook frame and caption style; the next
          Short answers the loop question).
"""

import os

# Kit gate: entry must be 1-280 UTF-8 characters.
MIN_ENTRY_CHARS = 1
MAX_ENTRY_CHARS = 280

HOOK = "HOOK 0-2:alarm CU;'AI MADE $ OVERNIGHT';'I woke richer' Loop:how?"
CAPS = "CAPS:word-by-word,white/black stroke,low3rd;$yellow."
MAP = (
    "MAP:0-2 hook,2-8 alarm+bal,8-14 02:00 swap,14-20 03:30 claim,"
    "05:00 stake,20-24 fail,24-30 payoff+Q."
)
TOOLS = "TOOLS:GPT,11Labs 1.1x,CapCut,9:16."
NEXT = "NEXT:same hook/caps;ans Q"

PARTS = (HOOK, CAPS, MAP, TOOLS, NEXT)


def build_entry() -> str:
    """Join the formula parts in order into the final entry text."""
    return " ".join(PARTS)


def check_gate(text: str) -> None:
    """Fail loudly if the entry text ever leaves the 1-280 char gate."""
    n = len(text.encode("utf-8"))
    if not MIN_ENTRY_CHARS <= n <= MAX_ENTRY_CHARS:
        raise SystemExit(
            f"entry gate violated: {n} UTF-8 chars, "
            f"must be {MIN_ENTRY_CHARS}-{MAX_ENTRY_CHARS}"
        )


def main() -> None:
    entry = build_entry()
    check_gate(entry)
    out_dir = os.environ.get("OUTPUT_DIR") or os.path.join(os.sep, "output")
    out_path = os.path.join(out_dir, "entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
