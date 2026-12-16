"""Write the load-bearing excuse to /output/entry.txt."""

import os

LINE = (
    "The TODO said remove after launch, but billing now reconciles to its "
    "double-count and alerts page without its extra ping — deleting the "
    "workaround would fix the code and break the truth."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, "the gate takes 1 to 200 characters"
    assert "\n" not in LINE, "one line only"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
