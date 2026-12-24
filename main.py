"""Write the router's one-line excuse to /output/entry.txt."""

import os

LINE = (
    "Sorry, parental controls cut you off at 10 p.m. — "
    "I do not care that the child on this call signs your paycheck."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
