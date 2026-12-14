"""Product Photo Prompt Formula entry.

A reusable fill-in formula for e-commerce hero shots, plus one worked
example so the formula can be copied and adapted immediately.

Why each slot earns its place:
- PRODUCT names the hero and its finish, so the model stops inventing.
- SURFACE grounds the object; wet slate, linen, and oak tell stories.
- BACKGROUND color or gradient sets contrast against the product.
- ANGLE and LENS fix perspective: 45 degrees and 85mm flatter goods.
- LIGHTING names direction and quality, never just "good lighting".
- PROP adds one believable detail, droplets rather than a crowd.
- The closing guards, ultra-sharp and true color, protect the listing.
- No text and no hands keep the frame clean for a storefront crop.
Swap any slot, keep the order, and the prompt stays reproducible.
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
