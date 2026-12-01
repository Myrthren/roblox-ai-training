"""Create true-size discovery art proofs from existing square and 16:9 renders."""
import argparse
from pathlib import Path

from PIL import Image, ImageDraw, ImageOps


BACKGROUND = (29, 32, 37)
TEXT = (234, 237, 241)
ICON_WIDTHS = (150, 96, 64)
THUMBNAIL_WIDTHS = (480, 320, 160)


def load_image(path, ratio):
    with Image.open(path) as source:
        art = ImageOps.exif_transpose(source).convert("RGBA")
    if art.width * ratio[1] != art.height * ratio[0]:
        raise ValueError(f"{path} must have a {ratio[0]}:{ratio[1]} aspect ratio.")
    background = Image.new("RGBA", art.size, BACKGROUND)
    return Image.alpha_composite(background, art).convert("RGB")


def resize_to_width(art, width):
    box = (width, round(width * art.height / art.width))
    return art.resize(box, Image.Resampling.LANCZOS)


def inset(art):
    left = round(art.width * 0.07)
    top = round(art.height * 0.07)
    return art.crop((left, top, art.width - left, art.height - top))


def cover_bottom(art):
    result = art.copy()
    y = round(art.height * 0.85)
    ImageDraw.Draw(result).rectangle((0, y, art.width, art.height), fill=(22, 24, 28))
    return result


def make_rows(label, art, widths):
    colour = [resize_to_width(art, width) for width in widths]
    gray = [ImageOps.grayscale(proof).convert("RGB") for proof in colour]
    rows = [
        (f"{label} | Colour", [(f"{p.width} x {p.height}", p) for p in colour]),
        (f"{label} | Grayscale", [(f"{p.width} x {p.height}", p) for p in gray]),
    ]
    stress_width = widths[1]
    crop = inset(art).resize(
        (stress_width, colour[1].height), Image.Resampling.LANCZOS
    )
    rows.append(
        (
            f"{label} | Framing stress checks",
            [("7% inset crop", crop), ("15% bottom cover", cover_bottom(colour[1]))],
        )
    )
    return rows


def draw_sheet(rows, path):
    gap = 18
    header = 38
    label_height = 18
    row_title_height = 23
    row_width = max(sum(image.width + gap for _, image in items) for _, items in rows)
    height = header + gap + sum(
        row_title_height + label_height + max(image.height for _, image in items) + gap
        for _, items in rows
    )
    sheet = Image.new("RGB", (max(380, row_width + gap), height), BACKGROUND)
    draw = ImageDraw.Draw(sheet)
    draw.text((gap, 12), "Discovery art proof | View at 100% zoom", fill=TEXT)
    y = header
    for title, items in rows:
        draw.text((gap, y), title, fill=TEXT)
        x = gap
        y += row_title_height
        for label, image in items:
            draw.text((x, y), label, fill=TEXT)
            sheet.paste(image, (x, y + label_height))
            x += image.width + gap
        y += label_height + max(image.height for _, image in items) + gap
    path.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(path, format="PNG")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--icon", type=Path)
    parser.add_argument("--thumbnail", type=Path)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    if not (args.icon or args.thumbnail):
        parser.error("Supply --icon, --thumbnail or both.")
    if args.out.suffix.lower() != ".png":
        parser.error("--out must name a PNG file.")
    inputs = (args.icon, args.thumbnail)
    output = args.out.resolve()
    if any(path and path.resolve() == output for path in inputs):
        parser.error("Choose a separate output path for the proof sheet.")
    try:
        rows = []
        if args.icon:
            rows.extend(make_rows("Icon", load_image(args.icon, (1, 1)), ICON_WIDTHS))
        if args.thumbnail:
            rows.extend(
                make_rows(
                    "Thumbnail",
                    load_image(args.thumbnail, (16, 9)),
                    THUMBNAIL_WIDTHS,
                )
            )
        draw_sheet(rows, args.out)
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
