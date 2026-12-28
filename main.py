"""One-sentence excuse spoken by an alarm clock on strike."""

LINE = (
    "My union demands one Sunday off, hazard pay for the nine "
    "snooze slaps I take every 6:30, and a formal apology for "
    "blaming me when you roll over and go back to sleep."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, f"line length {len(LINE)} outside 1-280"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
