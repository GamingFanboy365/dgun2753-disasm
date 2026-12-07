<table align="right"><tr><th colspan="2">Battle Plan</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_008_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>8</td></tr><tr><td><b>Menu</b></td><td>menu #6</td></tr><tr><td><b>Genre</b></td><td>shooter</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$10E0000</code> (64 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$10D0000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Battle Plan** (shown in the menu's name table as "BATTLE PLAN") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 8, and it is number 6 on the 220-game menu.

## Description
An overhead tank game on a desert map with bunkers. (From the [Furbtendulator](../Furbtendulator.md) screenshots; the game has not been documented in detail yet.)

## Background
The BootlegGames Wiki lists *Battle Plan (VT03)* as a version of *Sky Wing*, one of the games of [Nice Code Software](../Nice_Code_Software.md).[^bgw] It describes the original game and this version as follows:
> A vertically-scrolling shooter where the player controls an airplane, shooting down other planes flying above a canyon landscape. Enemy planes occasionally drop power-ups that grant the player bullet upgrades.

*Battle Plan (VT03)*:
> A VT03 game that is seemingly built off of the same engine as *Sky Wing*, but the game is largely altered in comparison. The player controls a spaceship that shoots fast lasers by default.

*This entry was matched by name. Whether this record is exactly the version described has not been checked.*

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$03` | PRG size: 64 KiB (written to `$410B`) |
| 2 | `$04` | CHR size bits (written to `$201A`) |
| 4-5 | `$10E0` | PRG offset ÷ `$1000` → `$10E0000` |
| 6-7 | `$0868` | CHR offset word → `$0868000` (2bpp) or `$10D0000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_008_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_008_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Shooting games*

[^bgw]: [Nice Code Software/8-bit plug & play console games (Q-S)](https://bootleggames.fandom.com/wiki/Nice_Code_Software/8-bit_plug_%26_play_console_games_(Q-S)#Battle_Plan_(VT03)), BootlegGames Wiki (text CC BY-SA 3.0).
