#!/usr/bin/env python3
import os
import sys

ENTRY = """DIY scented candle inspired by Mahogany Teakwood — original blend; public notes only.

Vessel: 8 oz straight-side jar, 73 mm diameter. Wick: CDN 10 (cotton), tabbed, pre-waxed.

Wax: 200 g soy wax (GW 464). Fragrance load: 20 g (10%). Split: mahogany 8 g, teakwood 6 g, dark oak 4 g, frosted lavender 2 g. Check: 8+6+4+2 = 20 g. total fill = 200 g + 20 g = 220 g.

Steps: 1) Weigh 200 g wax; reserve 20 g for sinkhole top-up. 2) Melt to 80 C in double boiler. 3) Remove from heat; cool to 70 C. 4) Add 20 g fragrance; stir 2 min. 5) Cool to 55 C; pour slow to avoid air pockets. 6) Glue wick tab to jar base; center wick with holder; let set undisturbed 24 h. 7) Reheat reserved 20 g wax to 65 C; top-up sinkhole flush for flat surface.

Cure 14 days at room temperature before first burn.

Trim the wick to 5 mm before every burn; first burn until melt pool reaches jar edge; stop at 10 mm wax remaining; max burn 4 h.
"""

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {output_path}")

if __name__ == "__main__":
    main()