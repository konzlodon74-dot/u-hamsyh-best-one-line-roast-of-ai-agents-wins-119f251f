#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents Wins - entry program."""

import os

ROAST = "An AI agent is just a meeting that never ends, with a manager agent, a standup, and a human on standby to click Approve."


def main():
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ROAST + "\n")


if __name__ == "__main__":
    main()
