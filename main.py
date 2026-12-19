import os

ENTRY = """Black Opium-inspired kitchen perfume: 30.0g batch, 15% oils, 50ml bottle (35ml fill, headspace to shake).
Top (bright pear, peppery spark): pear fragrance oil 0.40g, pink pepper essential oil 0.20g.
Heart (creamy white flowers): jasmine fragrance oil 0.55g, orange blossom fragrance oil 0.45g.
Base (vanilla-coffee warmth): vanilla fragrance oil 1.20g, black coffee fragrance oil 1.00g, patchouli essential oil 0.40g, cedarwood essential oil 0.30g.
Cosmetic-grade oils total 4.50g; perfumer's alcohol 25.50g; total 30.0g.
Wear gloves, ventilate, keep from flame, eyes and children. Tare a glass cup on a 0.01g pocket scale; add base, heart, then top. Stir in half the alcohol, funnel into the bottle, rinse the cup with the rest, add it, label the date. Macerate dark 3 weeks, shaking daily; strip-test at weeks 1 and 2 as alcohol harshness fades into a vanilla-coffee dry-down. Chill overnight, paper-filter if cloudy, rest 3 days. Patch test on inner elbow and wait 24 hours before wearing."""


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    _ = input_dir
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
