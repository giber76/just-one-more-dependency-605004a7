"""Write the one-line entry for 'Just One More Dependency'."""

import os

LINE = (
    "Please, just one more tiny dependency — it removes unused "
    "packages, comes with 312 of its own, and has politely asked "
    "not to be first."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
