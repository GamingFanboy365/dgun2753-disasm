<table align="right"><tr><th colspan="2">Bubbles</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_086_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>86</td></tr><tr><td><b>Menu</b></td><td>none (unlisted)</td></tr><tr><td><b>Genre</b></td><td>puzzle</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$1760000</code> (16 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$13B8000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Bubbles** (shown in the menu's name table as "BUBBLES") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 86, and it is not in any of the menu's game lists, so it cannot be selected.

## Unused menu preview
<table align="left"><tr><td align="center"><img src="../images/Preview_086.png" width="256" alt="The preview picture the menu has for this game"><br><sub>The preview picture the menu has for this game</sub></td></tr></table>

The menu keeps a 64×64 preview picture for every launch record, and shows the one for the game under the cursor. This game is never on a menu page, so its picture is never shown. It was viewed by patching the menu's game list in an emulator. See [Unused content#Unused preview pictures](../Unused_content.md#unused-preview-pictures).
<br clear="all">

## Background
The BootlegGames Wiki lists *Bubbles (VT03)* as a version of *Magic Bubble*, one of the games of [Nice Code Software](../Nice_Code_Software.md).[^bgw] It describes the original game and this version as follows:
> A clone of *Tetris*. The tetrominoes are changed to bubble formations that are dropped inside of a water well.

*Bubbles (VT03)*:
> A VT03 conversion of *Magic Bubble*; the graphics are completely redrawn in comparison to the original. The bubble pieces are now colored in bright shades of red, yellow, green, and blue.

*This entry was matched by name. Whether this record is exactly the version described has not been checked.*

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$05` | PRG size: 16 KiB (written to `$410B`) |
| 2 | `$05` | CHR size bits (written to `$201A`) |
| 4-5 | `$1760` | PRG offset ÷ `$1000` → `$1760000` |
| 6-7 | `$09DC` | CHR offset word → `$09DC000` (2bpp) or `$13B8000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_086_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_086_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)
- [Unused content](../Unused_content.md)

---
*Categories: Games, Puzzle games, Unlisted games*

[^bgw]: [Nice Code Software/8-bit plug & play console games (M-O)](https://bootleggames.fandom.com/wiki/Nice_Code_Software/8-bit_plug_%26_play_console_games_(M-O)#Bubbles_(VT03)), BootlegGames Wiki (text CC BY-SA 3.0).
