"""make.fun entry: writes one text to $MAKEFUN_OUTPUT_DIR/entry.txt."""

import os
from pathlib import Path

ENTRY = "I was abducted by a very persuasive bakery."

LIMIT = 200


def main():
    text = " ".join(ENTRY.split())
    if not text or len(text) > LIMIT:
        raise SystemExit(f"entry length {len(text)} is outside 1..{LIMIT}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    # exactly one line, no trailing newline: the gate counts every character
    out_path.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} characters to {out_path}")


if __name__ == "__main__":
    main()
