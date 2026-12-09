"""Wi-Fi Password Punchline Sprint: one line of comedy about Wi-Fi passwords.

Writes the punchline to <output_dir>/entry.txt. Standard library only,
no network, no randomness, fully deterministic.
"""

import os
from pathlib import Path

LINE = (
    "Our guest Wi-Fi is called 'FBI Surveillance Van' and the password is "
    "'password123' - the neighbors stopped stealing it, not from fear, "
    "but from respect for the commitment to the bit."
)


def main() -> None:
    # The sealed gate accepts 1-240 characters of non-whitespace text.
    stripped = LINE.strip()
    if not stripped or len(stripped) > 240 or "\n" in stripped:
        raise ValueError("line must be one line of 1-240 characters")
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
