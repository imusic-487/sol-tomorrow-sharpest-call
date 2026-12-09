"""SOL Tomorrow: The Sharpest One-Line Call.

Writes one exact SOL/USD price call for Dec 10 to /output/entry.txt.
Fully self-contained and deterministic: no network, no randomness,
no time dependence. The call text is fixed at build time from the
live OKX SOL price fetched on 2026-12-10 ~00:19 CST (spot $62.46,
perpetual mark $62.42), with the FOMC decision landing 03:00 CST
on Dec 10 as the single catalyst. The invalidation level ($60.50,
just under the Dec 9 session low area) makes the call falsifiable
in a single sentence.
"""

import os

ENTRY = (
    "SOL hits $66 on Dec 10 as the Fed's rate cut forces perp shorts to "
    "buy back above $64, squeezing price higher; below $60.50 the call "
    "is dead."
)


def main() -> None:
    text = ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    if out_dir:
        try:
            os.makedirs(out_dir, exist_ok=True)
            with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(text)
            return
        except OSError:
            pass
    os.makedirs("output", exist_ok=True)
    with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
