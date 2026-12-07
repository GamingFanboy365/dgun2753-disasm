<table align="right"><tr><th colspan="2">Hunter Alone</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_097_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>97</td></tr><tr><td><b>Menu</b></td><td>menu #81</td></tr><tr><td><b>Genre</b></td><td>shooter</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$1794000</code> (16 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$14B0000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Hunter Alone** (shown in the menu's name table as "HUNTER ALONE") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 97, and it is number 81 on the 220-game menu.

## Description
An overhead action game in a fortress; the title shows a commando. (From the [Furbtendulator](../Furbtendulator.md) screenshots; the game has not been documented in detail yet.)

## Background
The BootlegGames Wiki lists *Hunter Alone (VT03)* as a version of *The Archer*, one of the games of [Nice Code Software](../Nice_Code_Software.md).[^bgw] It describes the original game and this version as follows:
> The player controls an archer who heavily resembles Green Arrow, and has to shoot at goblins from below. The goblins hover over two open gates in the background, which drop rolling spiked obstacles.

*Hunter Alone (VT03)*:
> A VT03 conversion; the graphics are completely redrawn in comparison to other versions.

*This entry was matched by name. Whether this record is exactly the version described has not been checked.*

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$05` | PRG size: 16 KiB (written to `$410B`) |
| 2 | `$05` | CHR size bits (written to `$201A`) |
| 4-5 | `$1794` | PRG offset ÷ `$1000` → `$1794000` |
| 6-7 | `$0A58` | CHR offset word → `$0A58000` (2bpp) or `$14B0000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_097_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_097_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Shooting games*

[^bgw]: [Nice Code Software/8-bit plug & play console games (0-A)](https://bootleggames.fandom.com/wiki/Nice_Code_Software/8-bit_plug_%26_play_console_games_(0-A)#Hunter_Alone_(VT03)), BootlegGames Wiki (text CC BY-SA 3.0).
