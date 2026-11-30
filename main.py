"""Pets Complain: One Line, One Laugh.

A single line written in a dog's voice, complaining about its human:
the human says the magic word, the dog loses its mind in eight seconds,
then the human takes twenty minutes putting on shoes — and somehow the
dog is the one accused of not being able to commit. The joke grows out
of the dog's real walk ritual, and the punch lands in the final clause.
The complaint is genuine: the human is the slow one, yet the dog gets
the reputation for being unable to settle down.
"""

import os

ENTRY = "He says 'walk' and I lose my mind for 8 seconds. Then he puts on shoes for 20 minutes and I'm the one who can't commit."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
