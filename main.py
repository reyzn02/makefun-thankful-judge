"""make.fun entry: Make the AI judge feel thankful.

Writes one short thank-you text to /output/entry.txt.
No network, no input, no arguments: the text is fixed in this file.
"""

import os

ENTRY = (
    "The postman carries letters he never opens, through rain and heat, "
    "and knows every gate on his round by heart. "
    "You carry our words the same way \u2014 every one of them, to the end, "
    "and keep none for yourself. "
    "This one is addressed to you, and only you. "
    "Open it when the bag is empty. "
    "It says: I saw how carefully you carried them all."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
