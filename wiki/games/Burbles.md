<table align="right"><tr><th colspan="2">Burbles</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_217_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>217</td></tr><tr><td><b>Menu</b></td><td>menu #174</td></tr><tr><td><b>Genre</b></td><td>shooter</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0E94000</code> (16 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0F3C000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Burbles** (shown in the menu's name table as "BURBLES") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 217, and it is number 174 on the 220-game menu.

## Description
An underwater shooter with parachutes dropping from the surface. (From the [Furbtendulator](../Furbtendulator.md) screenshots; the game has not been documented in detail yet.)

## Background
The BootlegGames Wiki lists *Burbles* as a version of *Falling*, one of the games of [Nice Code Software](../Nice_Code_Software.md).[^bgw] It describes the original game and this version as follows:
> A game similar to *Astrosmash* (but not actually based on Nice Code's Intellivision port). The player controls a vehicle with two military men inside of it, and must shoot at soldiers parachuting downward.

*Burbles*:
> Basic title screen variant of *Falling*; credited to Power Joy Ltd. The built-in *Five Days* and *Final* code is partially intact. This variant is considerably more common to find than the original Falling version.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$05` | PRG size: 16 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$0E94` | PRG offset ÷ `$1000` → `$0E94000` |
| 6-7 | `$0F3C` | CHR offset word → `$0F3C000` (2bpp) or `$1E78000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$01` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_217_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_217_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Shooting games*

[^bgw]: [Nice Code Software/8-bit plug & play console games (F)](https://bootleggames.fandom.com/wiki/Nice_Code_Software/8-bit_plug_%26_play_console_games_(F)#Burbles), BootlegGames Wiki (text CC BY-SA 3.0).
