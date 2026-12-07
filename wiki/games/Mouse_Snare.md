<table align="right"><tr><th colspan="2">Mouse Snare</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_185_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>185</td></tr><tr><td><b>Menu</b></td><td>menu #144</td></tr><tr><td><b>Genre</b></td><td>puzzle</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0D80000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0FAE000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Mouse Snare** (shown in the menu's name table as "MOUSE SNARE") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 185, and it is number 144 on the 220-game menu.

## Description
A puzzle on a grid of dots with counters. (From the [Furbtendulator](../Furbtendulator.md) screenshots; the game has not been documented in detail yet.)

## Background
The BootlegGames Wiki lists *Mouse Snare* as a version of *Mine*, one of the games of [Nice Code Software](../Nice_Code_Software.md).[^bgw] It describes the original game and this version as follows:
> A clone of *Minesweeper*; it appears to be based on *Wa Di Lei* (挖地雷), a program that was developed by Gamesoft for Famiclone-based educational computer systems. The player is allowed to hit four mines until the game is over, rather than instantly losing upon hitting one mine.

*Mouse Snare*:
> A further modified version of *Mouse*, seemingly intended to remove visual similarities to Windows UI. All square tiles are changed to circles; the cat and mouse sprites are redrawn to fit within the circular tiles.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$0D80` | PRG offset ÷ `$1000` → `$0D80000` |
| 6-7 | `$0FAE` | CHR offset word → `$0FAE000` (2bpp) or `$1F5C000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_185_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_185_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Puzzle games*

[^bgw]: [Nice Code Software/8-bit plug & play console games (M-O)](https://bootleggames.fandom.com/wiki/Nice_Code_Software/8-bit_plug_%26_play_console_games_(M-O)#Mouse_Snare), BootlegGames Wiki (text CC BY-SA 3.0).
