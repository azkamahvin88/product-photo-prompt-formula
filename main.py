"""Write the product-photo prompt formula entry to entry.txt."""

import os

ENTRY = """FORMULA: Studio e-commerce photo of [product, material, color], centered on [surface] against seamless [background], [lighting + fill/rim], shot at [camera angle] with [lens + aperture], [style/mood], true-to-life color, sharp label and texture, soft shadow, negative space, square crop. Avoid: hands, props, clutter, warped text, glare hiding label.
EXAMPLE: Studio e-commerce photo of amber glass perfume vial with brushed-gold cap, centered on wet black slate against seamless charcoal backdrop, softbox upper-left + faint rim light, shot at 45° three-quarter view with 100mm macro lens at f/8, moody luxury editorial style, true-to-life color, sharp label and texture, soft shadow, negative space, square crop. Avoid: hands, props, clutter, warped text, glare hiding label."""


def main():
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(f"wrote {path} ({len(ENTRY)} chars, {len(ENTRY.split())} words)")


if __name__ == "__main__":
    main()
