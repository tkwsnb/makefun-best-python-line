from pathlib import Path

TEMPLATE_ASSIGNMENT = "_='_=%r;print(_%%_)'"
QUINE_INVOCATION = "print(_%_)"
ENTRY = ";".join((TEMPLATE_ASSIGNMENT, QUINE_INVOCATION))
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
