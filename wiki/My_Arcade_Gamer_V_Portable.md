| My Arcade Gamer V Portable |  |
|---|---|
| **Model** | DGUN-2573 |
| **Maker** | dreamGEAR (My Arcade brand) |
| **Chip** | [VT32](VT32.md) (V.R. Technology) |
| **Flash** | 32 MiB (S29GL256P) |
| **Games** | 220 on the menu, 248 launch records |
| **Screen** | 2.5-inch colour LCD (retail listing) |

The **My Arcade Gamer V Portable Gaming System** (model **DGUN-2573**) is a handheld game
system sold by dreamGEAR under its My Arcade brand. It has 220 built-in games.[^kohls]
It is built on V.R. Technology's [VT32](VT32.md), an enhanced NES-compatible "NES-on-a-chip".[^mame]

## Release
MAME dates both of its dumps to 2015.[^mame] The system was added to MAME in version 0.194.[^n3]
A retailer listing gives a UPC of 845620025732 and a release date of March 2017.[^n4]
Other models with "Gamer V" in the name, such as the Gamer V Classic, are different products.

## Versions
Two dumps of the flash are known. MAME calls them:

| MAME name | Description | SHA-1 |
|---|---|---|
| `dgun2573` | set 1, newer | `76a18458922e39abe1982f05f184babb5e65acf2` |
| `dgun2573a` | set 2, older | `c0119a13a47a5b784d0b834d1451973ff0b4a84f` |

MAME notes that the newer unit lacked a dreamGEAR logo but was otherwise physically identical,
and that some of set 2's menu graphics had not been updated to the "Panda" theme of the sports
games.[^mame] In the firmware, the two sets differ in the menu's hardware set-up code,
in a few bytes that look like build stamps, and in some game data. See [Unused content](Unused_content.md).

## Hardware
- **CPU and video**: the [VT32](VT32.md), a 6502-based NES-compatible chip with extended graphics (16-colour tiles, a larger palette) and sampled sound channels.
- **Storage**: one 32 MiB S29GL256P NOR flash holds the menu, every game and their graphics. See [ROM map](ROM_map.md).
- **Display**: a small colour LCD, set up by the menu over a serial interface (registers `$4140-$4142`).
- **Controls**: a D-pad, A, B, Select and Start, and volume buttons V+ and V−. A second controller port is read as player 2.

## Software
<table align="right"><tr><td align="center"><img src="images/Menu_page1.png" width="256" alt="The game menu (set 1, emulated)"><br><sub>The game menu (set 1, emulated)</sub></td></tr></table>

On power-on the [game menu](Game_menu.md) starts. It shows the 220 games, eight to a page, with a preview
picture of the selected game. Choosing a game copies its [launch record](Launch_record.md) to RAM, sets up the
VT32's banking for that game and jumps to it; the game then runs as if it were alone on a
cartridge.

The firmware also contains a hidden [factory test mode](Factory_test_mode.md), five [single-game product configurations](Single-game_product_configurations.md),
28 [hidden games](Hidden_games.md) and other [unused content](Unused_content.md).

---
*Categories: Hardware*

[^kohls]: [My Arcade Gamer V Portable Gaming System](https://www.kohls.com/product/prd-2919232/my-arcade-gamer-v-portable-gaming-system.jsp), Kohl's product listing (model DGUN-2573, 220 games, 2.5-inch screen, AV output).
[^mame]: [nes_vt32.cpp](https://github.com/mamedev/mame/blob/master/src/mame/nintendo/nes_vt32.cpp), MAME source.
[^n3]: [MAME 0.194 release notes](https://www.mamedev.org/?p=484), mamedev.org.
[^n4]: [dreamGEAR Gamer V Portable](https://www.newegg.com/p/050-0086-00066), Newegg listing.
