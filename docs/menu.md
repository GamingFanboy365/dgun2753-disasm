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
| `$3B` | `$76000` | data for the unused menu states (format not worked out) |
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
laid out like the others and is decoded. The pointers of screens 0-2 lead
into unrelated data, which is why forcing those states shows garbled
screens.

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
