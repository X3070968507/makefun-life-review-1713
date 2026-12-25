"""Write a one-line review of my own life in 2026."""

from pathlib import Path

REVIEW = (
    "2026 was a two-star movie: I paid for a gym I never visited, "
    "broke every resolution by February, and called naps character development."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(REVIEW, encoding="utf-8")


if __name__ == "__main__":
    main()
