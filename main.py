"""Write the funniest last words a phone says as its battery hits 1 percent."""

import os

LINE = "I survived 400 drops, one toilet, and a toddler. A Tuesday at 1 percent is what finally gets me."

def main():
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
