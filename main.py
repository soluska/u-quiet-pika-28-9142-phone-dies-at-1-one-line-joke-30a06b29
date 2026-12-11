"""One line about a phone dying at 1% battery.

The scene is the desperate charger hunt everyone recognises: the only
cable you can find is far too short, so you end up sitting on the floor
next to the socket. The turn reframes that undignified posture as a job
title -- you are no longer the phone's owner, you are its emotional
support human, staying close until it feels better.
"""

from pathlib import Path

LINE = (
    "At 1%, the only charger I find has a cable so short "
    "I'm cross-legged on the floor, my phone's emotional support human."
)


def main() -> None:
    # The gate accepts 1 to 140 characters of UTF-8 text; this line is 118.
    assert 1 <= len(LINE) <= 140
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
