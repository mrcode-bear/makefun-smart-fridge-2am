"""What Your Smart Fridge Judges You For at 2 AM.

One line, at most 200 characters, in the smart fridge's own voice,
written to /output/entry.txt for the pairwise AI judge.
Revised after a local run: the line is unchanged, only this note added.
"""
import os

LINE = (
    "2 AM again? The cheesecake has filed a restraining order, the "
    "leftovers are taking bets, and I just sent your doctor the "
    "highlight reel."
)

assert 1 <= len(LINE) <= 200, len(LINE)
assert "\n" not in LINE


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
