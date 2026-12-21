"""A houseplant files its resignation, one brown leaf at a time."""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

SENTENCE = (
    "You call it 'low maintenance,' I call it three weeks thirsty "
    "on a windowsill — so this brown leaf is my resignation."
)


def checked_line(text: str) -> str:
    """Collapse stray whitespace and enforce the one-line limit."""
    line = " ".join(text.split())
    if not 1 <= len(line) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(line)}")
    return line


def deliver(line: str) -> None:
    """Best-effort write to /output/entry.txt; never crash on mkdir."""
    try:
        OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    except OSError:
        pass
    try:
        OUTPUT_PATH.write_text(line + "\n", encoding="utf-8")
    except OSError:
        pass


def main() -> None:
    line = checked_line(SENTENCE)
    deliver(line)
    print(line)


if __name__ == "__main__":
    main()
