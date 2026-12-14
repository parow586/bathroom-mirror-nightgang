"""Write the bathroom-mirror note judged in this make.fun entry.

One sticky-note line: coffee poured, keys placed, and a compliment
checked twice before the day starts. Short enough for one sticky note.
"""

import os

NOTE_FRAGMENTS = [
    "Hey sleepyhead: coffee's poured, keys are by the door,",
    "and you look better than you feel. (I checked. Twice.) Love you.",
]


def sticky_note() -> str:
    return " ".join(NOTE_FRAGMENTS)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(sticky_note() + "\n")


if __name__ == "__main__":
    main()
