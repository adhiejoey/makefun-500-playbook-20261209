"""Write the shipped playbook to the competition output file.

Stdlib only. Reads playbook.txt (shipped in this repo) and writes it to
$MAKEFUN_OUTPUT_DIR/entry.txt, or /output/entry.txt when the env var is
unset (the program/v1 harness path).
"""

import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> int:
    source = HERE / "playbook.txt"
    text = source.read_text(encoding="utf-8")
    if not text.strip():
        print("playbook.txt is empty", file=sys.stderr)
        return 1
    if len(text) > 1000:
        print(
            f"playbook.txt is {len(text)} characters, over the 1000-character cap",
            file=sys.stderr,
        )
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} characters to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
