"""One-sentence growth idea for AgentQuest.

The sentence proposes a streak badge that rewards daily check-ins:
each consecutive day raises the badge level, a missed day resets
it to zero, and every level-up mints another badge, giving users
a clear reason to come back every day.
"""

import os

TEXT = "Add a streak badge that gains a level for every consecutive daily check-in and resets to zero after a missed day, so users return daily to protect their streak and each level-up mints another badge."

# The entry must be exactly one sentence, 1-240 characters long.
assert 1 <= len(TEXT) <= 240, "TEXT must be 1-240 characters"
assert TEXT.endswith("."), "TEXT must end with a single period"
assert TEXT.count(".") == 1, "TEXT must contain exactly one period"
assert "!" not in TEXT and "?" not in TEXT, "TEXT must not contain ! or ?"


def main():
    """Write the sentence to /output/entry.txt and print it."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
