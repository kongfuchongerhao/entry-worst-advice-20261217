#!/usr/bin/env python3
"""One Line: The Worst Advice You Ever Actually Followed -- entry.

Writes the entry text to entry.txt under MAKEFUN_OUTPUT_DIR
(default /output) and echoes it to stdout. Concrete advice (wing the wedding toast), confessed in one breath, with the lasting cost as the punchline: clapping-only status at family events.
"""
import os

ENTRY = "'Just wing the toast at your brother's wedding.' I did: now I'm only allowed to clap at family events."
MAX_CHARS = 140


def validate(text: str) -> int:
    assert "\n" not in text
    assert 1 <= len(text) <= MAX_CHARS, len(text)
    assert "wing the toast" in text
    assert text.endswith("clap at family events.")
    return len(text)


def main() -> None:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
