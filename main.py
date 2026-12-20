#!/usr/bin/env python3
"""Cake at the Fence — Wi-Fi Dies backup plan, one funny sentence.

Revision from v1 (fridge-as-campfire, expiry dates read aloud until
the milk gets a standing ovation):
- Active plan instead of passive scene: the narrator does something
  specific (takes a cake to the fence) to get back online, which is
  exactly what the judge brief asks a backup plan to state.
- One mechanism only (the neighbor's hotspot), with concrete props
  doing the work: cake as bribe, fence as border, the dog called by
  its full name like a formal summons.
- Twist in the final words: the full name is the hotspot password,
  so the odd ritual retroactively becomes the login procedure.
- Dropped filler ("also") for density: 129 characters, one sentence,
  reads cleanly aloud, no links/names/personal details.
"""

import os
from pathlib import Path

ENTRY = (
    "When the Wi-Fi dies, I take a cake to the fence and call my "
    "neighbor's dog by its full name, because that's his hotspot "
    "password."
)


def output_path() -> Path:
    override = os.environ.get("OUTPUT")
    if override:
        return Path(override)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return Path(out_dir) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    # Gate guard: one sentence, 1-240 chars, no embedded newline.
    assert 1 <= len(ENTRY) <= 240 and "\n" not in ENTRY
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
