<table align="right"><tr><th colspan="2">Icarian</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_098_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>98</td></tr><tr><td><b>Menu</b></td><td>none (unlisted)</td></tr><tr><td><b>Genre</b></td><td>shooter</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$179C000</code> (16 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$1798000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Icarian** (shown in the menu's name table as "ICARIAN") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 98, and it is not in any of the menu's game lists, so it cannot be selected.

## Unused menu preview
<table align="left"><tr><td align="center"><img src="../images/Preview_098.png" width="256" alt="The preview picture the menu has for this game"><br><sub>The preview picture the menu has for this game</sub></td></tr></table>

The menu keeps a 64×64 preview picture for every launch record, and shows the one for the game under the cursor. This game is never on a menu page, so its picture is never shown. It was viewed by patching the menu's game list in an emulator. See [Unused content#Unused preview pictures](../Unused_content.md#unused-preview-pictures).
<br clear="all">

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the title screen reads "ICARIAN" over a blue and white light streak, with "START" below it. The game is a fixed shooter in the style of Space Invaders: four rows of alien craft (flying saucers at the top, then winged creatures) move across a red background and drop shots, while the player's small ship moves left and right along the bottom and fires upward. Three orange bunkers stand above the ship and are worn away by shots. A small counter at the bottom right appears to show the remaining lives; no score was seen on screen.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$05` | PRG size: 16 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$179C` | PRG offset ÷ `$1000` → `$179C000` |
| 6-7 | `$0BCC` | CHR offset word → `$0BCC000` (2bpp) or `$1798000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_098_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_098_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)
- [Unused content](../Unused_content.md)

---
*Categories: Games, Shooting games, Unlisted games*
