#!/usr/bin/env python3
"""Self-Incriminating Bug Lines entry.

Candidates compared pairwise against the judge criteria (self-blame,
ordinary-reader laugh, blunder clear from the line alone, one-breath turn
on the last words, concrete fresh mistake):
  A. Charged twice for tapping Pay because the first tap felt too quiet.
  B. Resignation draft sent by pressing Send to see if Send worked.
  C. Locked out after entering the wrong PIN thrice to test the lock.
A beat B: fresher, shorter; B's resignation setup is stock and long.
A beat C: ordinary impatience anyone recognises; C's test logic feels
contrived and repeats "three". B beat C on stakes, but lost to A.
Winner: A.

Writes the chosen line to /output/entry.txt (UTF-8, 1-200 chars).
"""

import os

# Sharpened to subject-line form: cut filler so the turn lands on the
# last four words, "felt too quiet".
ENTRY = "Bug: App charged me twice because I kept tapping Pay — the first tap felt too quiet."


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
    except OSError:
        out_path = os.path.join(os.getcwd(), "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
