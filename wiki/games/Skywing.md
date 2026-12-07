<table align="right"><tr><th colspan="2">Skywing</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_016_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>16</td></tr><tr><td><b>Menu</b></td><td>menu #217</td></tr><tr><td><b>Genre</b></td><td>shooter</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$1230000</code> (64 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$1320000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Skywing** (shown in the menu's name table as "SKYWING") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 16, and it is number 217 on the 220-game menu.

## Description
A vertical shooter over jungle; the title shows a jet fighter. (From the [Furbtendulator](../Furbtendulator.md) screenshots; the game has not been documented in detail yet.)

## Background
The BootlegGames Wiki lists *Sky Wing (VT03)* as a version of *Sky Wing*, one of the games of [Nice Code Software](../Nice_Code_Software.md).[^bgw] It describes the original game and this version as follows:
> A vertically-scrolling shooter where the player controls an airplane, shooting down other planes flying above a canyon landscape. Enemy planes occasionally drop power-ups that grant the player bullet upgrades.

*Sky Wing (VT03)*:
> VT03 conversion of the 8-bit version; graphics are given added colors/shading. Uses similar player/enemy sprites to the original, with a fully-redrawn title screen and background graphics.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$03` | PRG size: 64 KiB (written to `$410B`) |
| 2 | `$04` | CHR size bits (written to `$201A`) |
| 4-5 | `$1230` | PRG offset ÷ `$1000` → `$1230000` |
| 6-7 | `$0990` | CHR offset word → `$0990000` (2bpp) or `$1320000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_016_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_016_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Shooting games*

[^bgw]: [Nice Code Software/8-bit plug & play console games (Q-S)](https://bootleggames.fandom.com/wiki/Nice_Code_Software/8-bit_plug_%26_play_console_games_(Q-S)#Sky_Wing_(VT03)), BootlegGames Wiki (text CC BY-SA 3.0).
