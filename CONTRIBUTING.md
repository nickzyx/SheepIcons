# Contributing an icon

## Draw for 12 pixels

Check out SheepIconStudio beside SheepIcons. From **SheepIcons**, open the
catalogue with the desktop app on macOS.

```sh
cargo run --locked --manifest-path ../SheepIconStudio/Cargo.toml -- .
```

Choose **+ New** in Studio. Use [diamond.sheepicon](sources/diamond.sheepicon)
as a reference if editing the JSON directly. Give the file and its `id` the same
base name. Use lowercase ASCII letters, numbers, hyphens and underscores.
Set the display name, credit the artist, and include artwork you can share
under this repository’s MIT license.

- Design a strong silhouette on a transparent 12 × 12 grid. A one-pixel
  gap between facets keeps a shape legible in a tab. Avoid text and hairlines.
- Supply a self-contained SVG with a viewBox, or import a transparent PNG
  in Studio. SVG imports use the ink colour by default. PNG imports preserve
  their original colours. Choose **Tint glyph** to use the alpha channel as a mask.
- Choose `card` and `ink` as `#RRGGBB` values for both `light` and `dark`.
  Check both at 1×. Leave the rim, rounding and shadow to Studio.
- A change to [style.json](style.json) affects every icon. Submit shared
  style changes separately with refreshed exports for the whole collection.

## Choose matching rules

Use only the keys that identify the design. Each key should have a single
owner within its group. For a manually selectable icon, use `"matches": {}`.

| Field in `matches` | Values, always arrays of strings |
| --- | --- |
| `instanceIcons` | Instance icon keys, including aliases such as `["stone", "stone_legacy"]` |
| `loaders` | Lowercase loader keys such as `["fabric"]` |
| `modrinth` | Exact managed pack project IDs, preserving case |
| `curseforge` | Exact managed pack project IDs, with numbers quoted |

Use the project ID for each modpack. The launcher prefers an
explicit tab icon, then a managed pack match, then a loader match, then an
instance icon key. The reserved `launcher` icon identifies the Library.
`grass` is the fallback for games.

## Export and check

Run these commands from **SheepIcons** with Rust, Python 3 and Pillow.
The two Cargo commands also work without the desktop app.

```sh
cargo run --locked --manifest-path ../SheepIconStudio/Cargo.toml --no-default-features -- export-all .
cargo run --locked --manifest-path ../SheepIconStudio/Cargo.toml --no-default-features -- validate .

python3 -m venv .venv
. .venv/bin/activate
python -m pip install 'Pillow>=10.1'
python scripts/check.py
python scripts/preview.py
```

Studio compares the decoded pixels with a fresh render. The Python check
runs independently in CI and checks source and export metadata, matching
rules, dimensions and image integrity.

For each design, submit `sources/<id>.sheepicon`, `icons/<id>/icon.json`,
all six exported PNGs and the refreshed [preview sheet](preview.png).
Keep the transparent padding around the 16 × 16 card.

| Scale | Light | Dark | Canvas |
| --- | --- | --- | --- |
| 1× | `light.png` | `dark.png` | 18 × 18 px |
| 2× | `light@2x.png` | `dark@2x.png` | 36 × 36 px |
| 3× | `light@3x.png` | `dark@3x.png` | 54 × 54 px |
