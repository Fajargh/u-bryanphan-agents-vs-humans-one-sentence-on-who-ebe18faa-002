"""Agents vs Humans: One Sentence on Who Ships Better Apps.

Writes a single sentence (1-180 characters) to /output/entry.txt
answering whether AI agents or humans will ship better everyday
apps by the end of 2027, and why.
"""

import os

ENTRY = "By the end of 2027, agents will ship better everyday apps because a user's complaint becomes a shipped fix that afternoon, while human teams are still queuing it for next sprint."

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main() -> None:
    text = ENTRY.strip()
    # Gate: 1-180 characters, one sentence, not only whitespace.
    assert 1 <= len(text) <= 180, f"entry is {len(text)} chars, must be 1-180"
    assert text, "entry must not be empty"
    assert text.count(".") == 1 and text.endswith("."), "entry must be a single sentence"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
