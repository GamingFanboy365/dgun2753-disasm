<table align="right"><tr><th colspan="2">Girl</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_094_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>94</td></tr><tr><td><b>Menu</b></td><td>menu #78</td></tr><tr><td><b>Genre</b></td><td>puzzle</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$1784000</code> (16 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$16F8000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Girl** (shown in the menu's name table as "GIRL") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 94, and it is number 78 on the 220-game menu.

## Description
A tile puzzle; the title shows a blue-haired girl. (From the [Furbtendulator](../Furbtendulator.md) screenshots; the game has not been documented in detail yet.)

## Background
The BootlegGames Wiki lists *Girl (VT03)* as a version of *Maze Maid*, one of the games of [Nice Code Software](../Nice_Code_Software.md).[^bgw] It describes the original game and this version as follows:
> A girl automatically walks until she stops at a sign. The player must navigate the girl through the maze according to the signs to get to the exit.

*Girl (VT03)*:
> VT03 conversion of the original *Maze Maid*; graphics are given added colors/shading. Uses similar background graphics to the original, with a fully-redrawn player sprite and title screen.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$05` | PRG size: 16 KiB (written to `$410B`) |
| 2 | `$05` | CHR size bits (written to `$201A`) |
| 4-5 | `$1784` | PRG offset ÷ `$1000` → `$1784000` |
| 6-7 | `$0B7C` | CHR offset word → `$0B7C000` (2bpp) or `$16F8000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_094_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_094_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Puzzle games*

[^bgw]: [Nice Code Software/8-bit plug & play console games (M-O)](https://bootleggames.fandom.com/wiki/Nice_Code_Software/8-bit_plug_%26_play_console_games_(M-O)#Girl_(VT03)), BootlegGames Wiki (text CC BY-SA 3.0).
