"""Your fridge light saw everything at 2 a.m."""
import os

LINE = (
    "The fridge light is the only coworker who applauds every time "
    "I make a bad decision at 2 a.m."
)
OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def write_entry():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    return OUTPUT_FILE


def main():
    # v2: late-night fridge applause, one line.
    print(write_entry())


if __name__ == "__main__":
    main()
