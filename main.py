import os

ENTRY = """Mahogany Dusk — original inspired-by kitchen candle (not the brand formula)

Makes one 200 g candle in a 220 ml / 75 mm heatproof jar.
Weigh: 182 g soy wax flakes; 18 g fragrance total (9% load) — 7 g mahogany, 6 g black teakwood, 3 g dark oak, 2 g frosted lavender fragrance oils. Wick: 1x CD-12 cotton wick (about 2 g), sized for a 75 mm jar.

1. Glue the wick dead-centre in the clean, dry jar; warm the jar slightly.
2. Melt the wax in a double boiler to 75°C, stirring gently. Never melt wax over direct heat.
3. Off the heat, cool to 65°C, add all 18 g fragrance, and stir slowly 2 minutes; lavender stays a cool top note over the woods.
4. Pour at 55–60°C in one slow stream. Centre the wick with a chopstick across the rim.
5. Cool undisturbed 24 hours, trim wick to 5 mm, cure 7–10 days before first burn; teakwood and oak deepen as it rests.

Burn safely: never leave it unattended, burn at most 4 hours at a time on a heatproof surface, and stop when 10 mm of wax remains.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
