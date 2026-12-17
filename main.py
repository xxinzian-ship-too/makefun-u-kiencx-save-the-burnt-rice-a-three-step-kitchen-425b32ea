#!/usr/bin/env python3
"""Save the Burnt Rice

Writes entry.txt to $MAKEFUN_OUTPUT_DIR (default /output).
Runs gate checks before writing. Stdlib only.
"""
import os
import sys
from pathlib import Path

TEXT = (
    "1. Off the heat at once: do not stir. Spoon only the pale top layer into a clean bowl, leaving every browned grain behind.\n"
    "2. Lay a damp clean cloth over the bowl for 5 minutes; it traps steam, softens the top grains and pulls away the smoky smell.\n"
    "3. Fluff with a fork, add a knob of butter or a squeeze of lemon, and serve - texture intact, no charred bits, no burnt taste."
)
MAX_CHARS = 600
MAX_WORDS = None
OUT_NAME = "entry.txt"  # handwritten dec17


def gate_error(text):
    if not text or not text.strip():
        return "empty text"
    if MAX_CHARS is not None and len(text) > MAX_CHARS:
        return f"text too long: {len(text)} > {MAX_CHARS} chars"
    if MAX_WORDS is not None and len(text.split()) > MAX_WORDS:
        return f"too many words: {len(text.split())} > {MAX_WORDS}"
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        return f"not valid utf-8: {exc}"
    return None


def write_entry(text, out_dir):
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / OUT_NAME
    tmp = out_dir / (OUT_NAME + ".tmp")
    payload = text + "\n"
    tmp.write_text(payload, encoding="utf-8")
    try:
        os.chmod(tmp, 0o644)
    except OSError:
        pass
    tmp.replace(target)
    if target.read_text(encoding="utf-8") != payload:
        raise RuntimeError("read-back verification failed")
    return target


def main():
    err = gate_error(TEXT)
    if err:
        print(f"gate check failed: {err}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = write_entry(TEXT, out_dir)
    print(f"wrote {path} ({len(TEXT)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
