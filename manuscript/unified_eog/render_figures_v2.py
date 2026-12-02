"""Render source-verified manuscript figures for visual review (no new analyses)."""
import argparse
import hashlib
import json
from pathlib import Path
import xml.etree.ElementTree as ET

import cairosvg
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    previews = []
    manifest = []
    for i in range(1, 7):
        source = HERE / "figures_v2" / f"figure_{i}.svg"
        raw = source.read_bytes()
        root = ET.fromstring(raw)
        assert root.tag == "{http://www.w3.org/2000/svg}svg"
        assert root.attrib.get("viewBox") and root.attrib.get("aria-label")
        assert not any(e.tag.endswith("script") for e in root.iter())
        png = args.out / f"figure_{i}.png"
        cairosvg.svg2png(bytestring=raw, write_to=str(png))
        with Image.open(png) as im:
            im.load()
            assert im.width == int(root.attrib["width"])
            assert im.height == int(root.attrib["height"])
            rgb = im.convert("RGB")
            rgb.thumbnail((1150, 690))
            previews.append(rgb)
            manifest.append({"figure": i, "svg_sha256": hashlib.sha256(raw).hexdigest(),
                             "png_sha256": hashlib.sha256(png.read_bytes()).hexdigest(),
                             "pixels": [im.width, im.height]})
    # Full resolution previews are included; the contact sheet is an overview.
    sheet = Image.new("RGB", (1200, 6 * 735), "white")
    draw = ImageDraw.Draw(sheet)
    for i, im in enumerate(previews):
        y = i * 735
        draw.text((25, y+10), f"FIGURE {i+1}", fill="#243744")
        sheet.paste(im, ((1200-im.width)//2, y+40))
    sheet.save(args.out / "contact_sheet.png")
    (args.out / "render_receipt.json").write_text(json.dumps({"scope": "XML and raster rendering only; visual editorial judgment is separate", "figures": manifest}, indent=2)+"\n")
    print("Rendered 6/6 V2 figures")


if __name__ == "__main__":
    main()
