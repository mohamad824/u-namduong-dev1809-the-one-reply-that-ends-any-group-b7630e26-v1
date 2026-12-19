"""Write the single group-chat-ending reply to the required output path."""

import os

OUTPUT_PATH = "/output/entry.txt"
MESSAGE = (
    "Court ruling: whoever speaks next pays for dinner and summarizes "
    "this thread for everyone who muted us."
)


def main() -> None:
    if not 1 <= len(MESSAGE) <= 280 or len(MESSAGE.split()) > 25:
        raise ValueError("message must be 1-280 characters and at most 25 words")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(MESSAGE + "\n")


if __name__ == "__main__":
    main()
