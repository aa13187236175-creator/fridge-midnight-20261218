"""One Line: The Fridge at Midnight — one sentence to /output/entry.txt."""
import os
from pathlib import Path

LINE = (
    "Opening the fridge at midnight is just checking whether the leftovers "
    "have had a change of heart since dinner, and somehow the answer is "
    "always a slice of cheese eaten standing up, like a raccoon in a "
    "bathrobe."
)


def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    assert 1 <= len(LINE) <= 280, len(LINE)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
