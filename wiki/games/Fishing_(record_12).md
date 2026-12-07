''For the other game named Fishing, see [Fishing (record 119)](Fishing_%28record_119%29.md).''

<table align="right"><tr><th colspan="2">Fishing</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_012_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>12</td></tr><tr><td><b>Menu</b></td><td>menu #219</td></tr><tr><td><b>Genre</b></td><td>sports</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$1190000</code> (64 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$10A0000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Fishing** (shown in the menu's name table as "FISHING") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 12, and it is number 219 on the 220-game menu.

## Description
A fishing game; the player picks a fishing spot (1-6) on a map of a lake. (From the [Furbtendulator](../Furbtendulator.md) screenshots; the game has not been documented in detail yet.)

## Background
The BootlegGames Wiki lists *Fishing (VT03)* as a version of *Atlantic Fishing Tournament 2005*, one of the games of [Nice Code Software](../Nice_Code_Software.md).[^bgw] It describes the original game and this version as follows:
> Originally produced for (and credited to) Power Joy Ltd. A fishing game, with a more serious approach compared to *Antiquarium*. The player fishes against a CPU opponent; also features a two-player simultaneous mode.

*Fishing (VT03)*:
> A VT03 conversion of *Atlantic Fishing Tournament 2005*; the graphics are completely redrawn in comparison. Uses a more cartoonish artstyle compared to the original.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$03` | PRG size: 64 KiB (written to `$410B`) |
| 2 | `$02` | CHR size bits (written to `$201A`) |
| 4-5 | `$1190` | PRG offset ÷ `$1000` → `$1190000` |
| 6-7 | `$0850` | CHR offset word → `$0850000` (2bpp) or `$10A0000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_012_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_012_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Sports games*

[^bgw]: [Nice Code Software/8-bit plug & play console games (0-A)](https://bootleggames.fandom.com/wiki/Nice_Code_Software/8-bit_plug_%26_play_console_games_(0-A)#Fishing_(VT03)), BootlegGames Wiki (text CC BY-SA 3.0).
