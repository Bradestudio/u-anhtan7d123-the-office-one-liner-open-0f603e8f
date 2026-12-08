"""The Office One-Liner Open entry.

Writes a single office-life joke to /output/entry.txt.

Stdlib only, deterministic, no network, no file reads outside this
program. The joke text is embedded below as a constant.
"""

import os

JOKE = (
    "My manager scheduled a meeting about why we have too many "
    "meetings. It ran over, so we scheduled a follow-up."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
