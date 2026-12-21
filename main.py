"""The cat's own one-line excuse for knocking something over.

Why it lands: the cat refuses the premise entirely, reframing destruction
as interior design, then closes with flat, unapologetic ownership. That
deadpan lack of remorse is exactly how cats actually behave.
"""

import os
from pathlib import Path

LINE = (
    "I didn't knock it over; I promoted it to floor level, where it "
    "finally has room to breathe — and no, I'm not sorry."
)
MAX_CHARS = 280


def emit() -> None:
    assert LINE, "line must not be empty"
    assert LINE == LINE.strip(), "line must not be padded"
    assert "\n" not in LINE and "\r" not in LINE, "line must be single-line"
    assert len(LINE) <= MAX_CHARS, f"line exceeds {MAX_CHARS} characters"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"{len(LINE)} characters")


if __name__ == "__main__":
    emit()
