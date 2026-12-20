"""Write one fridge complaint to /output/entry.txt."""

import os

ENTRY = (
    "You rehearsed your breakup speech to me at 2 AM; "
    "I've kept your baking soda since 2019. "
    "One of you was supposed to absorb odors."
)


def main() -> None:
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    if not 1 <= len(ENTRY) <= 139:
        raise ValueError("entry must be 1 to 139 characters")
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
