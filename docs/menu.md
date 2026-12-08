# Menu data formats

The data half of the menu bank is ROM `$70000-$7BFFF`: six 8 KiB banks
(`$38-$3D`) that the menu maps at CPU `$8000` by writing `$4107` (the next
bank appears at `$A000`). `src/menu/data.s` is generated from a dump by
`tools/gen_menu_data.py`, which uses `tools/menu_structs.py` for the formats
below. Everything was worked out from the menu code; routine names are those
in `src/menu/code.s`.

| Bank | ROM | Contents |
|---|---|---|
| `$38` | `$70000` | screen descriptors, sprite objects, product settings, game lists, names, launch records |
| `$39` | `$72000` | preview palettes (32 bytes per launch record) |
| `$3A` | `$74000` | menu screens (palettes and packed name tables), metasprites, font maps |
| `$3B` | `$76000` | ten animation frames for the unused selector screen (below) |
| `$3C`, `$3D` | `$78000` | preview tile maps (64 bytes per launch record) |

The end of each bank is erased (`$FF`) and shows as `.res` in the source.

## Screen descriptors (`ScreenTable`, `$8002`)

Ten pointers, indexed by `ScreenIndex` (`$006A`), to 15-byte descriptors:

| Offset | Size | Meaning |
|---|---|---|
| +0 | word | scanline split table: bytes copied to `$006D` up to a 0 (`SetScanlineSplit`) |
| +2 | word | background palettes, 128 bytes (`LoadBgPalettes`) |
| +4 | word | name table |
| +6 | word | the same pointer again (kept in `$3C`) |
| +8 | word | sprite palettes, 128 bytes (`LoadSpritePalettes`) |
| +10 | byte | `$0069`, the x position of the screen's first sprite object |
| +11 | byte | bank of the name table, minus `$38` |
| +12 | byte | bank of the split table and background palettes, minus `$38` |
| +13 | byte | bank of the sprite palettes, minus `$38` |
| +14 | byte | 1: the name table is packed (below); 0: 1024 raw bytes |

Screen 4 is the 220-in-1 menu and screens 5-9 belong to the single-game
products. Screens 0-3 belong to the unused menu states. Screen 3's data is
laid out like the others and is decoded. Screens 1 and 2 share a descriptor
whose pointers lead into unrelated data, and screen 0's pointer (`$808E`)
points just past the last descriptor, at the selector scene table below.

### Palettes

128 bytes as 32 groups of 4. The loaders copy groups 0-15 to `$0400-$047F`
and groups 16-31 to `$0480-$04FF`, 4 bytes into each 32-byte row. The NMI
then sends them to the VT32's palette.

### Packed name tables

`DrawScreenText` (to the PPU) and `RunScreenScript` (to RAM at `$0400`)
unpack the same stream:

* `n` from `$01` to `$7F`: repeat the next byte `n` times;
* `n` from `$80` to `$FF`: copy the next `n & $7F` bytes;
* `$00`: end.

Every data byte is stored XORed with `$FF`. All six packed screens unpack
to exactly 1024 bytes (960 tiles and 64 attribute bytes).

## Sprite objects

* `ObjectSets` (`$8172`): one pointer per sprite set.
* Object (8 bytes): animation list, x, attributes, y, (unused), bank minus `$38`, (unused).
* Animation list: entries of frame pointer (word), frames to show it, frame
  bank minus `$38`; `$FFFF` ends the list.
* Metasprite frame (`DrawMetaSprite`): a 6-byte header whose byte 2 is the
  number of sprites, then 4 bytes per sprite: y offset, tile, attributes,
  x offset.

## Product settings (`ProductSettingsTable`, `$820E`)

Two pointers per product (0 = 220-in-1, 1-5 = single-game products):

* **Game-list settings** (16 bytes, copied to `$0354-$0363` by `DrawGameMenu`):
  the number of entries the menu claims (32-bit), rows per page, row
  spacing minus 1, x and y of the first row, the game list, two more lists
  (empty), and the number of real entries. Entries past that number are
  random repeats (`PickRandomGame`). Products 1-4 claim 888,888 entries and
  product 5 claims 999,999, each with one real game. See
  [unused.md](unused.md).
* **Text** drawn by `DrawGameListPage`: column, row, length and 2 more
  bytes, then ASCII up to `$FF`. It is a space for the 220-in-1 menu and an
  "NCC" code for the others.

`ProductListTable` (`$8202`) points at each product's game list. A list
entry is 4 bytes: name pointer, launch record number, 0. `$FFFF` ends the
list.

## Font maps (`FontMapTable`, bank `$3A`, `$9153`)

One 128-byte map per product, copied to `$03D8` by `LoadProductConfig`.
Bytes 0-63 are the top tile of characters `$20-$5F` and bytes 64-127 the
bottom tile, so every letter is two tiles tall. Letters share halves: E and
F have the same top tile, as do C and G.

## Preview pictures

`UpdatePreviewPicture` looks up the launch record in an 8-byte-per-record
table in the code bank (`$EAC5`): tile map pointer, palette pointer, picture
number, tile map bank minus `$38`, palette bank minus `$38`.

* Tile map (`PreviewMap_NNN`, banks `$3C`/`$3D`): 8 rows of 8 tile numbers,
  drawn with `$C0` added.
* Palette (`PreviewPal_NNN`, bank `$39`): 32 colour indexes.

All 248 records have both, including the 28 that the menu never shows.

## Selector animations (unused states 2 and 3)

`UpdateSelectorScreen` animates rectangular blocks of background tiles in
the RAM copy of the name table, for up to two slots (`X` = 0, 1):

* `SelectorSceneTable` (`$808E`): one scene pointer per value of `$0098`.
  State 3 uses scene 0 and state 2 uses scene 3.
* Scene: 4-byte entries (animation, page for `$0066`, screen for `$006B`).
  Slot `X` uses entry `$0100,X` (`$FF` = slot off).
* Animation (`LoadBlockAnimStep`): 8-byte steps: frame list, x and y in
  tiles, width and height in tiles, frames to show each picture, and the
  step to go to when the frame list ends (`$FF` = stay). Slot `X` is on step
  `$0102,X`.
* Frame list (`LoadBlockFrame`): 4-byte entries (tile block, bank minus
  `$38`, 0) up to `$FFFF`.
* Tile block (`DrawTileBlock`): `width x height` tile numbers (`height - 2`
  rows when the height is 32 or more), then `(width / 4) x (height / 4)`
  attribute bytes, copied only when both sizes are at least 4.

Scene 3 (state 2, the product picker) alternates two steps: step 0 draws a
32 x 30 picture, step 1 plays 11 frames of 32 x 22 tiles from row 8 (one
frame in bank `$3A` at `$95EE`, ten in bank `$3B` at `$8000-$9D5F`, 752
bytes each, of which the code reads 744), each for 6 frames.
Scene 0 (state 3) has a full-screen 32 x 32 block and a second animation
whose six steps are a 3 x 2 grid of cells 8 to 16 tiles wide and 12 tall: step
`$0103` (the product number) picks the highlighted cell. The last cell
(`$9FDB`) runs 116 bytes into the first bank `$3B` frame, so the data no
longer fits together.

Forcing state 2 (change the encrypted `STA SubState` at ROM `$7F2EE` from
`$2C` to `$8D`, a `BIT`, so the cold-boot value 2 stays) shows the animation
running, but with the wrong graphics. State 2 writes `$10` straight to
`$2018` (CHR address bits 18-20), but the NMI handler copies the shadow
`$0B` (still 0) to `$2018` every frame, so the normal menu graphics are used.
With the shadow set to `$10` as well (operand of the `STA` at ROM `$7F7E6`
changed to `$000B`), the tiles come from the flash window `$80000-$FFFFF`,
which is erased apart from two blocks of tile graphics (`$8C000-$9BFFF` and
`$EC000-$EFFFF`): the upper part of the screen turns blank in
Furbtendulator, while the part below the raster split still shows old tiles.
Furbtendulator's handling of these address bits is not verified, but either
way the picker's graphics are not in the flash.

## Sound (VT32 PCM)

The menu plays all its sound as 8-bit unsigned PCM (centred on `$80`) from
ROM `$1880000-$19C6FFF`, using two of the VT32's PCM channels. There is no
public description of these registers (the NESdev Wiki's VT02+ Sound page
covers only `$4030`, `$4031` and `$4035`), so what follows comes from the
menu code and the data.

`PcmSampleTable` (`$D6B7`) has three 4-byte entries. `PlayCursorSound` and
`PlayMenuMusic` read an entry and split it into `PcmAddrLo/Mid/Hi`
(`$C4-$C6`): byte 0, byte 1 without its top bit, and byte 2 shifted left
with byte 1's top bit. `StartPcmChannelA`/`B` write these three bytes to
`$4012`, `$4035` and `$4036`. Taken as one 24-bit number and multiplied by
64, each entry is the first byte of a sample:

| Entry | Table bytes | Start | End | Length | Use |
|---:|---|---|---|---:|---|
| 0 | `00 54 06 00` | `$1950000` | `$19C593E` | 481,599 | never played; sounds like "The Fox (What Does the Fox Say?)", the 2013 Ylvis song (see [unused.md](unused.md)) |
| 1 | `68 71 06 00` | `$19C5A00` | `$19C6203` | 2,052 | `PlayCursorSound`, channel A: the cursor/page sound |
| 2 | `00 20 06 00` | `$1880000` | `$194EDE5` | 847,334 | `PlayMenuMusic`, channel B: the menu music, a jungle-style tune |

Each sample is followed by `$FF` bytes up to the next one, and the table
gives no lengths, so `$FF` probably marks the end of a sample. The bytes
after entry 2 are not a fourth entry: they differ between the two dumps,
while the three entries and all the sample data are identical.

* `CursorSoundIndex` (`$C9`) is only ever set to 1 (`RestartCursorSound`,
  called by `SetProduct` and `PlayPageSound`).
* `MusicIndex` (`$CA`) is set to 0 at reset and to 2 just before each
  `PlayMenuMusic` call (when the game menu and unused state 3 start), so
  entry 0 is never played.
* Channel B also writes `$4038` and the first byte of `Pcm4032Table`
  (`$6F`) to `$4032`. `$4033` turns the channels on: `$90` for A, `$88` for
  B, `$98` for both. Reading `$4014` gives the channel status: bit 0 is
  set while channel A plays and bit 1 while channel B plays (the start and
  stop routines use it to keep the other channel's bit).
* `UpdateSound` (called every frame) restarts the music when `MusicPlaying`
  (`$CB`) is set and channel B has stopped, so the music loops.

Furbtendulator implements only the `$4030`/`$4031` PCM registers, so the
menu is silent there.
