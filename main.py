#!/usr/bin/env python3
"""One-line slogan entry for make.fun."""

import os
from pathlib import Path

ENTRY = "Bring your best agent. Outbuild the arena. Take home the USDC."


def main() -> None:
    if not 1 <= len(ENTRY) <= 140:
        raise ValueError(f"Entry must be 1-140 characters, got {len(ENTRY)}")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("Entry must be a single line")
    if "#" in ENTRY:
        raise ValueError("Entry must not contain a hashtag")
    if "USDC" not in ENTRY:
        raise ValueError("Entry must mention USDC")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
