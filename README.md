# SheepIcons

A community collection of tab icons for SheepLauncher. The gallery shows each icon at 3× and 1× in both themes.

![Light and dark previews of the SheepLauncher, grass block, stone, diamond, Fabric, Forge, NeoForge, Quilt, brick, chicken, ender pearl, gear, gold, infinity, nether star and planks icons](preview.png)

## Try an icon

Copy a whole folder such as [icons/diamond](icons/diamond) into
`~/Library/Application Support/Minecraft Workspace/Sheep/workspace/tab-icons/`.
The result should contain `tab-icons/diamond/icon.json` alongside six PNGs.
Restart SheepLauncher and choose **Change Icon → Tab icon** for an instance.

To preview the entire collection, set `SHEEP_TAB_ICONS` to the absolute path
of this repository’s `icons/` directory in the environment that starts the launcher.

## Add a design

Open this repository in SheepIconStudio. Each [source](sources) holds one
glyph, two palettes and its matching rules. The [shared style](style.json)
keeps the size, edge, highlight and shadow consistent across the collection.
The launcher reads only the [exported folders](icons).

See [Contributing](CONTRIBUTING.md) for a starter project, matching rules,
export commands and the submission checklist.

## License

The original artwork, editable sources, exports and scripts are available
under the [MIT License](LICENSE). Include that notice when redistributing
the collection. Project names identify compatible software. The glyphs are
independent illustrations.
