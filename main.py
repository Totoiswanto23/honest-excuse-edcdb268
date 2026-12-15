"""Write the one-line honest excuse for a missed deadline to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Sorry, I did the easy 10% on Monday to build momentum, "
    "then spent the rest of the week carefully not disturbing it."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 280 or "\n" in ENTRY:
        raise ValueError("entry must be one line of 1-280 characters")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {target.name} ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
