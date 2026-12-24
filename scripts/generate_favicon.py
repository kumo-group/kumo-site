
#!/usr/bin/env python3
from pathlib import Path
from io import BytesIO

import cairosvg
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "packages/ui/src/assets/brand"

SVG = r'''<svg width="263" height="264" viewBox="0 0 263 264" fill="none" xmlns="http://www.w3.org/2000/svg">
    <g clip-path="url(#kumo_round_bl_132)">
        <path d="M0 0H150L0 150V0Z" fill="#1168FB"/>
        <path d="M172 0H263V92L91 264H0V172L172 0Z" fill="#11CAFB"/>
        <path d="M263 114V264H113L263 114Z" fill="#F59E0B"/>
    </g>
    <defs>
        <clipPath id="kumo_round_bl_132">
            <path d="M53.5 0H263V210.5L209.5 264H132A132 132 0 0 1 0 132V53.5L53.5 0Z" fill="white"/>
        </clipPath>
    </defs>
</svg>'''


def main():
    OUTPUT.mkdir(parents=True, exist_ok=True)

    png_path = OUTPUT / "favicon.png"
    ico_path = OUTPUT / "favicon.ico"

    # Generate high-resolution PNG.
    png_data = cairosvg.svg2png(
        bytestring=SVG.encode("utf-8"),
        output_width=1024,
        output_height=1028,
    )
    png_path.write_bytes(png_data)

    # Generate multi-resolution ICO.
    image = Image.open(BytesIO(png_data)).convert("RGBA")
    image.save(
        ico_path,
        format="ICO",
        sizes=[
            (16, 16),
            (32, 32),
            (48, 48),
            (64, 64),
            (128, 128),
            (256, 256),
        ],
    )

    print(f"Generated: {png_path}")
    print(f"Generated: {ico_path}")


if __name__ == "__main__":
    main()
