"""Write the Kitchen Candle recipe card to /output/entry.txt.

Reserve-pour method: hold back a tenth of the scented wax, then use it
to seal the sinkholes that form around the wick as the candle sets.
"""

import os

CARD = """MAHOGANY TEAKWOOD, KITCHEN VERSION - one 220g candle, reserve-pour method
Original inspired-by blend, public notes only: rich mahogany + black teakwood lead, dark oak under, frosted lavender a cool edge.
Weigh 194g soy-coconut wax + 26g oil (12% load): 10g mahogany, 8g black teakwood, 5g dark oak, 3g frosted lavender. CD-14 wick (about 2g) centred in a 300ml heatproof jar, fill 1cm below rim.
1. Melt wax to 80C in a bain-marie; warm and dry the jar.
2. Off heat at 65C stir oil in slowly, 2 full minutes, no bubbles.
3. At 57C pour 90% slowly down the wick; keep 10% back.
4. After 1 hour poke relief holes round the wick, warm reserve to 60C, top up level: this seals sinkholes that drown wicks.
5. Cool undisturbed 24h, trim wick to 5mm, cure 10 days.
Fix ladder: tunnelling after 2h burn = wick one size up next pour; mushrooming/soot = trim shorter, wick one size down; weak scent = cure longer, never past 12% load.
Safety: heatproof dish, max 4h, never unattended, stop at 1cm wax left.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(CARD)


if __name__ == "__main__":
    main()
