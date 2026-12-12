"""Validate the collection layout, exported metadata and PNGs."""

import json
import re
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
METADATA = ("schemaVersion", "id", "name", "author", "license", "matches")


def read_json(path):
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except ValueError as error:
        raise ValueError(f"{path}: {error}") from error
    if not isinstance(data, dict):
        raise ValueError(f"{path}: expected an object")
    return data


def check_style():
    style = read_json(ROOT / "style.json")
    bounds = {
        "radius": (0, 8), "border": (0, 3), "scale": (0.1, 1),
        "gradient": (0, 1), "highlight": (0, 1), "shadow": (0, 1),
    }
    if style.keys() != bounds.keys():
        raise ValueError(f"style.json: expected {', '.join(bounds)}")
    for key, (low, high) in bounds.items():
        if type(style[key]) not in (int, float) or not low <= style[key] <= high:
            raise ValueError(f"style.json: {key} must be between {low} and {high}")


def check_asset(path):
    # Match the launcher's local override limits.
    if path.is_symlink() or not path.is_file() or path.stat().st_size > 128 * 1024:
        raise ValueError(f"{path}: expected a regular file no larger than 128 KiB")
    return path


def check_png(path, scale):
    check_asset(path)
    size = (18 * scale, 18 * scale)
    try:
        with Image.open(path, formats=["PNG"]) as image:
            if image.mode != "RGBA" or image.size != size or image.is_animated:
                raise ValueError(f"expected a static {size[0]}x{size[1]} RGBA PNG")
            image.verify()
        with Image.open(path, formats=["PNG"]) as image:
            if image.getchannel("A").getextrema() != (0, 255):
                raise ValueError("expected transparent padding and an opaque card")
    except (OSError, ValueError, SyntaxError, Image.DecompressionBombError) as error:
        raise ValueError(f"{path}: {error}") from error


def check_matches(icon, matches, owners):
    if not isinstance(matches, dict):
        raise ValueError(f"{icon}: matches must be an object")
    for group, values in matches.items():
        if group not in ("instanceIcons", "loaders", "modrinth", "curseforge"):
            raise ValueError(f"{icon}: unknown matches group {group!r}")
        if not isinstance(values, list):
            raise ValueError(f"{icon}: matches.{group} must be an array")
        for value in values:
            if not isinstance(value, str) or not value.strip() or value != value.strip():
                raise ValueError(f"{icon}: invalid matches.{group} value {value!r}")
            key = (group, value)
            if key in owners:
                raise ValueError(f"{icon}: matches.{group} {value!r} already used by {owners[key]}")
            owners[key] = icon


def main():
    check_style()
    sources = sorted((ROOT / "sources").glob("*.sheepicon"))
    ids = {path.stem for path in sources}
    exports = {path.name for path in (ROOT / "icons").iterdir() if path.is_dir()}
    for icon in sorted({"launcher", "grass"} - ids):
        raise ValueError(f"missing required source {icon}.sheepicon")
    for icon in sorted(exports - ids):
        raise ValueError(f"icons/{icon} has no corresponding source")

    owners = {}
    for path in sources:
        icon = path.stem
        source = read_json(path)
        if not re.fullmatch("[a-z0-9_-]+", icon) or source.get("id") != icon:
            raise ValueError(f"{path}: id must match the filename and use [a-z0-9_-]+")
        if type(source.get("schemaVersion")) is not int or source["schemaVersion"] != 1:
            raise ValueError(f"{path}: expected schemaVersion 1")
        for field in ("name", "author", "license", "glyph"):
            if not isinstance(source.get(field), str) or not source[field].strip():
                raise ValueError(f"{path}: missing or empty {field}")
        for theme in ("light", "dark"):
            palette = source.get(theme)
            if not isinstance(palette, dict) or set(palette) != {"card", "ink"} or not all(
                isinstance(value, str) and re.fullmatch(r"#[0-9a-fA-F]{6}", value)
                for value in palette.values()
            ):
                raise ValueError(f"{path}: expected {theme} card and ink as #RRGGBB")
        if not isinstance(source.get("preserveColor", False), bool):
            raise ValueError(f"{path}: preserveColor must be true or false")
        check_matches(icon, source.get("matches"), owners)
        folder = ROOT / "icons" / icon
        if folder.is_symlink():
            raise ValueError(f"{folder}: icon folders cannot be symbolic links")
        metadata = read_json(check_asset(folder / "icon.json"))
        expected = {field: source[field] for field in METADATA}
        # Studio omits empty match arrays from exported metadata.
        expected["matches"] = {k: v for k, v in source["matches"].items() if v}
        if metadata != expected:
            raise ValueError(f"icons/{icon}/icon.json differs from {path.name}")
        for theme in ("light", "dark"):
            for scale, suffix in enumerate(("", "@2x", "@3x"), 1):
                check_png(folder / f"{theme}{suffix}.png", scale)
    print(f"Validated {len(ids)} icons and {6 * len(ids)} PNGs")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as error:
        sys.exit(str(error))
