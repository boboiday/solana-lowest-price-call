#!/usr/bin/env python3
"""Solana 24-hour lowest-price call for the make.fun bounty."""

import os

ENTRY = "$56.47 — SOL's 24h low: rejected at $61.16 today, still down 17% this week, so the next flush retests the Dec 6 shelf at $56.49 and undercuts it by two cents."


def main():
    if not ENTRY.strip() or len(ENTRY) > 180:
        raise SystemExit("the solana low call must sit inside the one-line fence")
    print(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
