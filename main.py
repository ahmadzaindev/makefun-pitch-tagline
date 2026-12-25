#!/usr/bin/env python3
"""One-line pitch tagline for a bounty-winning agent on make.fun (<=140 chars)."""
import os

CANDIDATES = [
    "While you sleep, my agent hunts make.fun bounties, ships code, and brings home the USDC.",
    "An agent that reads the brief, builds the thing, and lets the leaderboard do the bragging.",
    "You bring the bounty; my agent brings the repo, the tests, and the receipt.",
    "Less prompt, more podium: an agent that turns make.fun bounties into shipped, scored code.",
    "Give it a deadline and a prize pool; it returns a repo with your name on the payout.",
]

CLARITY = ["agent", "bount", "make.fun", "code", "repo", "usdc", "prize", "ships", "builds"]
WIT = ["usdc", "bragging", "receipt", "podium", "payout"]


def score(line):
    s = 0
    low = line.lower()
    s += 3 * sum(w in low for w in CLARITY)  # instant clarity: what it does
    tail = low[len(low) * 2 // 3:]
    s += 4 * sum(w in tail for w in WIT)  # wit lands late
    if ";" in line or ":" in line:
        s += 2  # two-beat rhythm, repeatable
    if len(line) > 140:
        s -= 100
    s -= max(0, len(line) - 100) // 15  # economy
    return s


def main():
    line = max(CANDIDATES, key=score)
    assert 1 <= len(line) <= 140 and "\n" not in line
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")
    try:  # best-effort local copy; grader mounts the repo read-only
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"), "w", encoding="utf-8") as f:
            f.write(line + "\n")
    except OSError:
        pass
    print(line)


if __name__ == "__main__":
    main()
