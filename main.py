#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Washing Machine Gave for Eating One Sock.

Writes one first-person line (at most 160 characters) to
/output/entry.txt. Deterministic, standard library only, and
independent of the caller's working directory.
"""

from pathlib import Path

# A specific machine with a specific grudge: the sock it kept, the
# cycle it ran, and the coins it is still angry about.
LINE = (
    "Yes, I ate the left blue-striped sock: 40 degrees, extra rinse, and "
    "you left coins in the pocket to chip my drum like I owe you rent."
)


def main() -> None:
    assert "\n" not in LINE, "entry must be one line"
    assert 1 <= len(LINE) <= 160, f"entry is {len(LINE)} chars, gate is 1-160"
    for out in (
        Path("/output/entry.txt"),
        Path(__file__).resolve().parent / "output" / "entry.txt",
    ):
        try:
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(LINE + "\n", encoding="utf-8")
        except OSError:
            continue
    print(f"washing machine excuse: {len(LINE)} chars")


if __name__ == "__main__":
    main()
