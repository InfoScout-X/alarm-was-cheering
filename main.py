"""Funniest Excuse for Sleeping Through Your Alarm.

Gate: /output/entry.txt, UTF-8, 1-140 characters.
"""

import os

ENTRY = (
    "I heard the alarm. I assumed it was cheering for how well I was "
    "sleeping, so I took a small bow, thanked it, and rolled over."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

# Creative note: an excuse for sleeping in works best when the
# sleeper rebrands laziness as some kind of quiet achievement.
# That shameless reframing is the joke: the worse the behaviour,
# the more heroic and deliberate the explanation tries to sound.
# Trade-off considered: a genuinely believable excuse would be less
# funny, because plausibility invites sympathy instead of laughter.
# Leaning into an obviously invented justification keeps the tone
# playful and lets the reader enjoy the audacity of the claim.
