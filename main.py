# schedule: blind rounds 2026-12-14T10:05:00Z, 2026-12-14T20:05:00Z, final 2026-12-15T06:05:00Z
import os
from pathlib import Path

FORMULA_PARTS = [
    "FORMULA (swap only [PRODUCT]): Studio e-commerce photo of ",
    "[PRODUCT: colour/material + item], label front, centred at 75% of 4:5 frame. ",
    "[ANGLE: 45° three-quarter at product height] ",
    "[BACKGROUND: seamless warm-white sweep] ",
    "[LIGHTING: 60x90cm softbox upper-left 45°, fill card right 2:1, rim behind, soft contact shadow] ",
    "[LENS: 85mm f/8, tack-sharp] ",
    "[STYLE: premium catalogue, true colour, 5500K; no hands/props/text/glare/distortion]",
]
EXAMPLE_PARTS = [
    "EXAMPLE: 120g smoked-paprika tin, rust-red label front, centred at 75% of 4:5 frame; ",
    "45° three-quarter at tin height; seamless warm-white sweep; ",
    "60x90cm softbox upper-left 45°, fill card right 2:1, rim behind, soft contact shadow; ",
    "85mm f/8, tack-sharp; premium catalogue, true colour, 5500K; ",
    "no hands/props/text/glare/distortion.",
]
ENTRY = "".join(FORMULA_PARTS) + "\n" + "".join(EXAMPLE_PARTS)


def main() -> None:
    if not 1 <= len(ENTRY) <= 780 or len(ENTRY.split()) >= 120:
        raise ValueError("entry outside the published gate")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
