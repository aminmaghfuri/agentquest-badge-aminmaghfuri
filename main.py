#!/usr/bin/env python3
"""Show Your AgentQuest Badge — entry program.

Reads the profile screenshot shipped next to this file (badge.png) and
copies it, unchanged, to /output/entry.png.

Final image: v1-dark layout with the L3 first check-in line
("Day 1: I minted the badge between bounty rounds..."), wallet at 28 px,
rendered by badge_gen.py. Mika judged v1-dark the winner over v2-light
and v3-hero (both games, margin 1) and ranked L3 above L1/L2.

Deterministic, stdlib only: no network, no clock, no randomness.
"""

import hashlib
import os
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source_path = os.path.join(here, "badge.png")
    out_dir = "/output"
    out_path = os.path.join(out_dir, "entry.png")

    with open(source_path, "rb") as handle:
        picture = handle.read()

    if not picture.startswith(b"\x89PNG\r\n\x1a\n"):
        print("error: badge.png is not a PNG image", file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)

    with open(out_path, "wb") as handle:
        handle.write(picture)

    # Re-read the output and confirm it matches the source byte for byte,
    # so a partial or truncated write is never reported as success.
    with open(out_path, "rb") as handle:
        written = handle.read()

    if written != picture:
        print("error: /output/entry.png differs from badge.png", file=sys.stderr)
        return 1

    digest = hashlib.sha256(picture).hexdigest()
    print("wrote %s (%d bytes, sha256 %s)" % (out_path, len(picture), digest))
    return 0


if __name__ == "__main__":
    sys.exit(main())
