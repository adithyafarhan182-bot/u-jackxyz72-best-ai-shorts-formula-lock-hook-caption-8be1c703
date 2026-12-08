"""Best AI Shorts Formula — Lock Hook, Caption & Retention.

Writes the 280-character formula to /output/entry.txt.
Deterministic, no network, no secrets.
"""

import os

ENTRY = (
    "0-2s:blk→6:00alarm,bal↑'Slept;AI farmed;1tx failed' loop:$?why? "
    "CAP:wordwise Monts64 low wht/blk;yel=#/time,red=fail. "
    "BEATS:2bal,5@02claim,9@03:30swap(rehook greedy?),13@05stake,"
    "17fail+fix,23$,28'tmrw beat me?'→alarm. "
    "Kling9:16+screenrec,11Labs1.05x,CapCut autocap/cut>.4s,1080/30"
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
