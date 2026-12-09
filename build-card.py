"""Build the 1200x630 Open Graph image for lemanuia.org.

The card uses only the approved Studio Kit palette and the high-resolution
transparent PNG exports committed beside this script. It deliberately avoids
live type and generic "Pacific" patterning, so the output needs no local fonts,
private workspace files, or dependencies beyond Pillow.

Run from anywhere with:  python3 build-card.py
"""

from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw


WIDTH, HEIGHT = 1200, 630
SUPERSAMPLE = 2

SUN_GOLD = (227, 167, 47)
DEEP_LAGOON = (11, 91, 90)
COCONUT_CREAM = (246, 240, 229)

ROOT = Path(__file__).resolve().parent
LOGO = ROOT / "logo-cream.png"
SYMBOL = ROOT / "symbol-lagoon.png"
OUTPUT = ROOT / "share-card.png"


def scaled(value: int) -> int:
    """Convert a final-output coordinate to the supersampled canvas."""
    return value * SUPERSAMPLE


def load_asset(path: Path, width: int) -> Image.Image:
    """Load and resize one approved transparent PNG."""
    if not path.is_file():
        raise SystemExit(f"Missing approved logo asset: {path}")
    with Image.open(path) as source:
        source.load()
        rgba = source.convert("RGBA")
    height = round(rgba.height * width / rgba.width)
    return rgba.resize((width, height), Image.Resampling.LANCZOS)


def tint_alpha(
    image: Image.Image,
    color: tuple[int, int, int],
    opacity: float,
) -> Image.Image:
    """Use an asset's antialiased silhouette as a translucent color field."""
    result = Image.new("RGBA", image.size, color + (0,))
    alpha = image.getchannel("A").point(lambda value: round(value * opacity))
    result.putalpha(alpha)
    return result


def build_card() -> Image.Image:
    """Compose at 2x, then reduce cleanly to the final social-card size."""
    canvas = Image.new(
        "RGBA",
        (scaled(WIDTH), scaled(HEIGHT)),
        DEEP_LAGOON + (255,),
    )
    draw = ImageDraw.Draw(canvas)

    # One civic gold rule echoes the Studio Kit and current website hero
    # without reintroducing the retired lattice or sawtooth motifs.
    draw.rectangle(
        (scaled(80), scaled(70), scaled(1120), scaled(74)),
        fill=SUN_GOLD + (255,),
    )

    # Keep the complete symbol visible. It is a quiet background field, not a
    # second competing logo or a cropped decorative pattern.
    symbol = tint_alpha(
        load_asset(SYMBOL, scaled(520)),
        COCONUT_CREAM,
        0.10,
    )
    symbol_x = scaled(650)
    symbol_y = (canvas.height - symbol.height) // 2 + scaled(14)
    canvas.alpha_composite(symbol, (symbol_x, symbol_y))

    # The approved outlined lockup carries all necessary text, leaving the
    # build independent of whichever fonts happen to be installed.
    logo = load_asset(LOGO, scaled(650))
    logo_x = scaled(80)
    logo_y = (canvas.height - logo.height) // 2 - scaled(8)
    canvas.alpha_composite(logo, (logo_x, logo_y))

    finished = canvas.resize((WIDTH, HEIGHT), Image.Resampling.LANCZOS)
    return finished.convert("RGB")


def main() -> None:
    card = build_card()
    card.save(OUTPUT, "PNG", optimize=True, compress_level=9)
    print(f"wrote {OUTPUT} ({card.width}x{card.height})")


if __name__ == "__main__":
    main()
