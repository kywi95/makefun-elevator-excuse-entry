"""Write one line: the elevator's excuse for stopping between floors."""

from pathlib import Path

ENTRY = (
    "I stopped between 3 and 4 because you pressed both, "
    "and I am not choosing sides in this."
)


def validate(entry: str) -> None:
    """Enforce the brief: exactly one non-empty UTF-8 line."""
    if "\n" in entry or "\r" in entry:
        raise ValueError("Entry must be exactly one line.")
    if not entry.strip():
        raise ValueError("Entry must not be whitespace only.")
    if len(entry) > 200:
        raise ValueError(f"Entry is {len(entry)} characters; keep it one short line.")
    entry.encode("utf-8")


def main() -> None:
    validate(ENTRY)
    try:
        target = Path("/output/entry.txt")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        target = Path(__file__).resolve().parent / "output" / "entry.txt"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"Wrote {len(ENTRY)} characters to {target}")


if __name__ == "__main__":
    main()
