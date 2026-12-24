"""One-Sentence Crypto Trader Cope of the Year."""

import os

TEXT = (
    "I didn't get liquidated this year; I made an involuntary, leveraged "
    "donation to my character development."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
