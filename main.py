"""A toaster's one-line excuse, delivered to a file."""

from pathlib import Path

EXCUSE = (
    "You have left my crumb tray unemptied since Easter, "
    "so I cremated your toast as a formal resignation letter."
)


def main() -> None:
    # Deterministic output: the same resignation, every run.
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
