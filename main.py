"""Write one fridge-light line (159 characters) to /output/entry.txt."""

from pathlib import Path

LINE = (
    "3 a.m., half your sister's birthday cake, bare hands: "
    "'Just straightening the cut.' Blame Dad at breakfast \u2014 "
    "I've lit three straightenings; it's a cupcake now."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
