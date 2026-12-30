"""The keys explain themselves, in one sentence.

Entry for the make.fun one-sentence excuse bounty: the keys, locked
inside on purpose, finally say why.
"""

import os

ENTRY = (
    "You carry us past the same lock 20 times a day and never once say thanks, "
    "so today we let the $90 locksmith collect the gratitude instead."
)

LIMIT = 200


def check(text):
    if "\n" in text or not text.strip():
        raise ValueError("one sentence only")
    if len(text) > LIMIT:
        raise ValueError("too long for this bounty")
    return text


def main() -> None:
    line = check(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print("keys entry:", len(line), "chars")


if __name__ == "__main__":
    main()
