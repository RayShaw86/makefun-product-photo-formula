"""Product Photo Prompt Formula entry.

A reusable fill-in formula for e-commerce hero shots, plus one worked
example so the formula can be copied and adapted immediately.
"""
import os

ENTRY = (
    "FORMULA: '[PRODUCT] on [SURFACE], [BACKGROUND color/gradient], shot at "
    "[ANGLE] with [LENS]mm lens, [LIGHTING: softbox left + rim light], [PROP], "
    "ultra-sharp, true color, e-commerce hero shot, no text, no hands.' "
    "EXAMPLE: 'Matte black water bottle on wet slate, deep teal gradient, 45° "
    "with 85mm lens, softbox left + rim light, water droplets, ultra-sharp, "
    "true color, e-commerce hero shot, no text, no hands.'"
)


def write_entry(text: str) -> str:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    return path


def main():
    # Formula + worked example, kept under the word cap.
    print(write_entry(ENTRY))


if __name__ == "__main__":
    main()
