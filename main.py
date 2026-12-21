"""Write the entry text to entry.txt in OUTPUT_DIR (default /output), creating the directory if needed."""

import os

ENTRY_LINE = "Sounds good. Call your mother. Also check your tire pressure, it's getting cold. I fixed the sink. No need to reply. Love, Dad"

def main():
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY_LINE + "\n")

if __name__ == "__main__":
    main()
