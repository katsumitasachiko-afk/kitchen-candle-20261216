#!/usr/bin/env python3
"""Kitchen Candle: Inspired-by Mahogany Teakwood - deterministic entry.txt builder.

Stdlib only. Writes $MAKEFUN_OUTPUT_DIR/entry.txt (default /output), creating the
directory if needed. No randomness, no timestamps: byte-identical across runs.
"""
import os

ENTRY = "\n".join([
    "Mahogany & Black Teakwood, inspired-by, own recipe, one 240ml/70mm glass tumbler.",
    "Weigh 180g soy wax (GW 464). Fragrance 14g, whole grams, woods dominant across the four public notes: rich mahogany 4g + black teakwood 4g + dark oak 3g = 11g woods, frosted lavender 3g as the cool lift. Arithmetic once: 4+4+3+3=14 and 180+14=194g fill (~215ml) leaving 25ml headroom.",
    "Center one CD-14 tabbed pre-waxed cotton wick in a clean, pre-warmed 40C jar.",
    "Melt wax to 75C in a double boiler. At 60C stir in all 14g fragrance for 2 min steady. At 55C pour slow down the side. Set 24h undisturbed at room temp; cure 7-14 days in dark before burning.",
    "Burn safety: trim wick to 5mm before first use; first burn to full melt pool edge; max 4h per session; stop at 10mm wax remaining; never unattended.",
    "Sinkhole or wet spot? Warm surface gently; top-pour a thin 55C seal layer; let reset 1h.",
    "Scent character: dark woods with cool lavender lift, woods dominant, no single note over 30% of FO.",
])

GATE_MIN, GATE_MAX = 1, 1000  # competition gate binding: entry.txt 1-1000 chars


def build() -> str:
    return ENTRY


def main() -> None:
    entry = build()
    n = len(entry)
    if not (GATE_MIN <= n <= GATE_MAX):
        raise SystemExit(f"gate violation: entry is {n} chars, allowed {GATE_MIN}-{GATE_MAX}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(entry)
    print(f"entry chars: {n}")
    print(f"wrote: {path}")


if __name__ == "__main__":
    main()