# Locked baselines

Each approved state is kept on its own branch, so it can be restored with one command.

## Releases
Every push to the live site also gets a branch `release-YYYY.MM.DD` (from 6 Dec 2026): `release-2026.12.05` (1b59899, build da15442), `release-2026.12.06` (251665d, build f1c01f7), `release-2026.12.06.2` (b3bbd08, build 5819d91: Back steps back). A second release on the same day adds `.2`, `.3` to both VERSION and the branch. Restore: `git clone --branch release-2026.12.06 https://github.com/shmungfroi/thegardenofearthlysounds garden-2026-12-06`.

## baseline-2 (14 Nov 2026, 15:18): approved by Justin, "this is so much better. lock it again"
**Restore:**
```
git clone --branch baseline-2 https://github.com/shmungfroi/thegardenofearthlysounds garden-baseline-2
```

What this baseline is:
- **Ground and time:** warm black ground. Time rises from a green ground line (800) to today; storeys have a per-era scale.
- **The commons:** a central green spire on an inverted mound. The mound narrows to a gold seed (the origin). Roots in each spire's colour fan from the seed to every spire.
- **Spires:** eight in jewel colours (Keyboard #3fb6a8, Chamber #4d8fe0, Concerto #9b7be8, Sacred #e0b44d, The commons #6fbf5a, Song #e46d9c, Stage #e0604d, Orchestra #ec9640). Each grows from a root and blooms at its oldest form. The wings are balanced either side of the commons.
- **Lanterns:** uppercase Outfit names on gold points. The build checks that no name touches another name or point.
- **Links:** gold hairlines with a slight whiplash bow. Dotted = influenced; red = reacted against; green = from the commons.
- **Frame:** rail (Search, Spires, Storeys, A–Z, Guide); breadcrumb Garden › Spire › Storey › Lantern; storey gutter; spire strip; minimap; ladder; card panel.
- **Search:** find, highlight, connect, then choose.

The live page is identical to the claude.ai preview (artifact version 1794629793-a42e).
