"""Three-Glass Mademoiselle: an original inspired-by DIY perfume recipe.

Writes the single entry text to /output/entry.txt (program/v1 gate:
UTF-8, 1-800 characters, not only whitespace).
"""

import os

ENTRY_TEXT = """Three-Glass Mademoiselle — inspired-by DIY perfume, makes 10 ml (not Chanel's formula).
Need: 10 ml spray bottle, 3 shot glasses, funnel, paper strips, 9 ml perfumer's alcohol or 190-proof grain alcohol.
1) Base: patchouli 2 drops, vetiver 1, vanilla 1, white musk 2. Heart: May rose 4, jasmine 2, lychee 2. Top: Sicilian orange 4, bergamot FCF 3 (lychee/vanilla/white musk = fragrance oils).
2) Add 3 ml alcohol to each glass; smell each accord on a strip, fix a drop at a time before they marry.
3) Funnel base, then heart, then top into the bottle. Shake 30 seconds, rest 30 minutes, shake again — done today, no long maceration.
Patch-test inside elbow; keep from flame, broken skin, eyes. Orange-bergamot opens bright, rose-jasmine-lychee blooms, patchouli-vetiver settles into vanilla musk."""


def validate(text):
    """Reject any text outside the sealed gate before it is written."""
    if not text.strip():
        raise ValueError("entry text must not be only whitespace")
    if not 1 <= len(text) <= 800:
        raise ValueError(f"entry text must be 1-800 characters, got {len(text)}")
    text.encode("utf-8")
    return text


def main():
    text = validate(ENTRY_TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
