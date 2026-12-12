"""Build the README swatch sheet at native 3× and 1× from Studio exports."""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
ORDER = ["launcher", "grass", "stone", "diamond", "fabric", "forge", "neoforge", "quilt"]
THEMES = [("light", "#F5F5F8", "#414553"), ("dark", "#22232A", "#DFDFE7")]
CELL, HEIGHT, MARGIN = 108, 148, 16


def preview():
    icons = sorted(
        (folder for folder in (ROOT / "icons").iterdir() if folder.is_dir()),
        key=lambda folder: (ORDER.index(folder.name) if folder.name in ORDER else len(ORDER), folder.name),
    )
    columns = min(len(ORDER), len(icons))
    rows = (len(icons) + columns - 1) // columns
    sheet = Image.new("RGB", (columns * CELL + 2 * MARGIN, rows * 2 * HEIGHT))
    draw = ImageDraw.Draw(sheet)
    font = ImageFont.load_default(size=14)
    for row in range(rows):
        for index, (theme, background, ink) in enumerate(THEMES):
            top = (2 * row + index) * HEIGHT
            draw.rectangle((0, top, sheet.width, top + HEIGHT), fill=background)
            for column, folder in enumerate(icons[row * columns : (row + 1) * columns]):
                x = MARGIN + CELL * column + CELL // 2
                for scale, offset in (("@3x", 19), ("", 85)):
                    with Image.open(folder / f"{theme}{scale}.png") as icon:
                        sheet.paste(icon, (x - icon.width // 2, top + offset), mask=icon)
                label = folder.name
                while draw.textlength(label, font=font) > CELL - 12:
                    label = label[:-2] + "…"
                draw.text((x, top + 120), label, font=font, anchor="mm", fill=ink)
    sheet.save(ROOT / "preview.png")


if __name__ == "__main__":
    preview()
