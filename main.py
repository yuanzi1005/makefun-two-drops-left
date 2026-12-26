"""A passive-aggressive note for a coffee pot with two drops.

The note stays impeccably polite by treating the two leftover
drops as a museum exhibit someone thoughtfully preserved for
the office. The gratitude is so formal it turns into the
accusation, and the guided tour gives every thirsty coworker
a time and a place to share the sting. No threats, no names,
just exhibit etiquette above an empty pot.

The entry is written to /output/entry.txt when that directory
is available, and always echoed to stdout.
"""

import os

ENTRY = (
    "Thank you for preserving two drops as a museum exhibit; "
    "the rest of us will admire them, thirsty, on the guided "
    "tour at nine."
)


def main() -> None:
    # One line, at most 180 characters, family-friendly note.
    assert len(ENTRY) <= 180, len(ENTRY)
    assert "\n" not in ENTRY
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        pass
    # Exhibit first, thirst second: politeness does the cutting.
    # A tour time makes the whole office complicit by nine.
    print(ENTRY)  # stdout mirrors entry.txt exactly


if __name__ == "__main__":
    main()
