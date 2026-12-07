<table align="right"><tr><th colspan="2">Contest</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_150_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>150</td></tr><tr><td><b>Menu</b></td><td>menu #112</td></tr><tr><td><b>Genre</b></td><td>shooter</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0C58000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0F4C000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Contest** (shown in the menu's name table as "CONTEST") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 150, and it is number 112 on the 220-game menu.

## Description
A space game on a blue board ("Contest"), one player against the computer. (From the [Furbtendulator](../Furbtendulator.md) screenshots; the game has not been documented in detail yet.)

## Background
The BootlegGames Wiki lists *Contest 2004* as a version of *Spider Man 2*, one of the games of [Nice Code Software](../Nice_Code_Software.md).[^bgw] It describes the original game and this version as follows:
> Hacked from the second level of Nice Code's port of the Atari game *Saboteur*. The player climbs up the face of a building, shooting at Dr. Octopus while dodging a single bouncing projectile.

*Contest 2004*:
> Changes the setting to an open arena in outer space; the player and opponents are changed to spaceships. This version features full movement, rather than the four-directional lock seen in *Spider Man 2*.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$0C58` | PRG offset ÷ `$1000` → `$0C58000` |
| 6-7 | `$0F4C` | CHR offset word → `$0F4C000` (2bpp) or `$1E98000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_150_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_150_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Shooting games*

[^bgw]: [Nice Code Software/8-bit plug & play console games (Q-S)](https://bootleggames.fandom.com/wiki/Nice_Code_Software/8-bit_plug_%26_play_console_games_(Q-S)#Contest_2004), BootlegGames Wiki (text CC BY-SA 3.0).
