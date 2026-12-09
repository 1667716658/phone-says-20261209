"""Write the funniest thing this phone would say if it could talk.

The line is written to entry.txt in the output directory.
"""

import os
from pathlib import Path

ENTRY = (
    "I've survived 4,000 drops, 300 updates, and your ex's 2 a.m. texts, "
    "so this crack isn't damage — it's my service record, and frankly, "
    "I deserve a medal and a case."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 200 or "\n" in ENTRY or ENTRY != ENTRY.strip():
        raise ValueError(
            f"entry must be one trimmed line of 1-200 characters, got {len(ENTRY)}"
        )
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
