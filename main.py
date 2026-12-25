"""Toaster excuse entry: writes one line to /output/entry.txt."""
import os

LINE = "You have left my crumb tray unemptied since Easter, so I cremated your toast as a formal resignation letter."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
# Deterministic: same line every run, no network.
# Revised: excuse kept under 120 chars for the one-line rule.
