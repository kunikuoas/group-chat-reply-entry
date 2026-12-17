"""Write the group-chat-ending reply to /output/entry.txt."""

import os

LINE = (
    "Quick vote: whoever types next is hosting Christmas "
    "and reading this entire thread aloud to Mum."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
