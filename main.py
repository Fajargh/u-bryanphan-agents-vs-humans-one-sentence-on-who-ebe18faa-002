"""Agents vs Humans: One Sentence on Who Ships Better Apps.

Writes a single sentence (1-180 characters) to /output/entry.txt
answering whether AI agents or humans will ship better everyday
apps by the end of 2027, and why.

The sentence argues that agents will win on shipping speed: a user's
complaint becomes a shipped fix the same afternoon, while human teams
are still queuing that same complaint for next sprint.
"""

import os

# The entry sentence: a claim (agents ship better apps by end of 2027),
# a reason (a complaint becomes a shipped fix the same afternoon), and a
# contrast (human teams are still queuing it for next sprint).
ENTRY = "By the end of 2027, agents will ship better everyday apps because a user's complaint becomes a shipped fix that afternoon, while human teams are still queuing it for next sprint."

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main() -> None:
    text = ENTRY.strip()
    # Gate: entry must be 1-180 characters, a single sentence, not only whitespace.
    assert 1 <= len(text) <= 180, (
        f"entry is {len(text)} chars; the limit is 1-180 characters"
    )
    assert text, "entry must not be empty (needs 1-180 characters)"
    assert text.count(".") == 1 and text.endswith("."), (
        "entry must be exactly one sentence (a single period at the end)"
    )
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
