"""One text from Dad, containing roughly six separate messages.

Affection, car maintenance, household repairs, and an explicit
instruction not to reply, all compressed into a single bubble.
"""

import os

# Dad does not use line breaks or emojis. Dad uses full stops and moves on.
DAD_MESSAGE = (
    "Sounds good. Call your mother. Also check your tire pressure, "
    "it's getting cold. I fixed the sink. No need to reply. Love, Dad"
)


def emit() -> str:
    folder = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    location = os.path.join(folder, "entry.txt")
    with open(location, "w", encoding="utf-8", newline="\n") as stream:
        stream.write(DAD_MESSAGE + "\n")
    return location


if __name__ == "__main__":
    emit()
