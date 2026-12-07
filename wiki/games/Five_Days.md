<table align="right"><tr><th colspan="2">Five Days</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_092_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>92</td></tr><tr><td><b>Menu</b></td><td>menu #76</td></tr><tr><td><b>Genre</b></td><td>action</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$177C000</code> (16 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$16E0000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Five Days** (shown in the menu's name table as "FIVE DAYS") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 92, and it is number 76 on the 220-game menu.

## Description
An overhead game on a field with walls and trees ("Five-Days"). (From the [Furbtendulator](../Furbtendulator.md) screenshots; the game has not been documented in detail yet.)

## Background
The BootlegGames Wiki lists *Five Days (VT03)* as a version of *Five Days*, one of the games of [Nice Code Software](../Nice_Code_Software.md).[^bgw] It describes the original game and this version as follows:
> A shooting game with a still soldier who cannot move, only aim. The player must shoot at incoming soldiers who sneak through gaps between buildings.

*Five Days (VT03)*:
> A VT03 conversion of the original *Five Days*; graphics are given added colors/shading.

*This entry was matched by name. Whether this record is exactly the version described has not been checked.*

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$05` | PRG size: 16 KiB (written to `$410B`) |
| 2 | `$05` | CHR size bits (written to `$201A`) |
| 4-5 | `$177C` | PRG offset ÷ `$1000` → `$177C000` |
| 6-7 | `$0B70` | CHR offset word → `$0B70000` (2bpp) or `$16E0000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_092_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_092_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Action games*

[^bgw]: [Nice Code Software/8-bit plug & play console games (F)](https://bootleggames.fandom.com/wiki/Nice_Code_Software/8-bit_plug_%26_play_console_games_(F)#Five_Days_(VT03)), BootlegGames Wiki (text CC BY-SA 3.0).
