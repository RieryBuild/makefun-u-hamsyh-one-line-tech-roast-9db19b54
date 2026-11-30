#!/usr/bin/env python3
"""One-Line Tech Roast — make.fun entry.

Writes a single roast line to /output/entry.txt (the path the bounty
rules name). Pure Python stdlib, no network, no input files.
Deterministic: the same line on every run, so the grader's two runs
produce identical output.

If /output is not writable (a local run outside the grader sandbox),
falls back to ./output/entry.txt so the program still runs end to end.

Line history (in-session revisions):
- v1/v2: "...then escalated to itself." — Gate-1 GLM review (Gonka,
  zai-org/GLM-5.3-Flash) REJECTed it: C2 3/5, "escalated to itself" is a
  fuzzy second beat that doesn't snap; fix prescribed: make the loop
  concrete with a transfer.
- v3: "...then transferred me to itself." — both lanes PASS (Kilo
  C1 5/C2 4/C3 4/C4 4/C5 5; Gonka C1 5/C2 4/C3 4/C4 4/C5 4), but BOTH
  lanes independently name "then" as filler and prescribe dropping it.
- v4 (this version): "...and transferred me to itself." — convergent
  reviewer prescription adopted; re-reviewed by both lanes before submit.
  If either lane REJECTs v4 on C1/C2, revert to v3 (two PASSes on file).
"""

import os

LINE = "I asked the chatbot for help; it asked me for help and transferred me to itself."

OUTPUT_PATH = "/output/entry.txt"
FALLBACK_PATH = "./output/entry.txt"


def write_entry(path: str) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


def main() -> None:
    try:
        write_entry(OUTPUT_PATH)
    except OSError:
        write_entry(FALLBACK_PATH)


if __name__ == "__main__":
    main()
