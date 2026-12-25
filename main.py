"""Write a one-line review of my own life in 2026."""

from pathlib import Path

REVIEW = (
    "Two stars: in 2026 I paid rent on time, ghosted my gym like an ex, "
    "and called coffee-fueled deadline panic a character arc."
)


def checked_review() -> str:
    """Return the review only if it stays one short line."""
    if not 1 <= len(REVIEW) <= 159 or "\n" in REVIEW:
        raise ValueError("review must be a single line of 1 to 159 characters")
    return REVIEW


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(checked_review(), encoding="utf-8")


if __name__ == "__main__":
    main()
