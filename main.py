"""Write the bug-report subject line entry."""

import os


def subject_line() -> str:
    parts = [
        "BUG: After I deleted all 412 photos to free up space,",
        "the app rudely shows an empty gallery instead of the 412 photos I deleted,",
        "and support keeps asking which of my zero backups I mean.",
    ]
    return " ".join(parts)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(subject_line())


if __name__ == "__main__":
    main()
