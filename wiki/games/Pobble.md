<table align="right"><tr><th colspan="2">Pobble</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_241_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>241</td></tr><tr><td><b>Menu</b></td><td>menu #206</td></tr><tr><td><b>Genre</b></td><td>action</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0F04000</code> (16 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0FBA000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Pobble** (shown in the menu's name table as "POBBLE") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 241, and it is number 206 on the 220-game menu.

## Description
A vertical game among clouds. (From the [Furbtendulator](../Furbtendulator.md) screenshots; the game has not been documented in detail yet.)

## Background
The BootlegGames Wiki lists *Pobble* as a version of *Fly on Cloud*, one of the games of [Nice Code Software](../Nice_Code_Software.md).[^bgw] It describes the original game and this version as follows:
> A fast-paced racing game where the player must reach the end of the track. The player controls a ship flying through the clouds, collecting coins while avoiding obstacles (such as flying birds and thunder clouds).

*Pobble*:
> Basic title screen variant of *Fly on Cloud*; credited to Power Joy Ltd. The built-in *Hot Speed* code is intact and unaltered. This variant is considerably more common to find than the original Fly on Cloud version.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$05` | PRG size: 16 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$0F04` | PRG offset ÷ `$1000` → `$0F04000` |
| 6-7 | `$0FBA` | CHR offset word → `$0FBA000` (2bpp) or `$1F74000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$01` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_241_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_241_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Action games*

[^bgw]: [Nice Code Software/8-bit plug & play console games (F)](https://bootleggames.fandom.com/wiki/Nice_Code_Software/8-bit_plug_%26_play_console_games_(F)#Pobble), BootlegGames Wiki (text CC BY-SA 3.0).
