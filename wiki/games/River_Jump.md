<table align="right"><tr><th colspan="2">River Jump</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_195_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>195</td></tr><tr><td><b>Menu</b></td><td>menu #197</td></tr><tr><td><b>Genre</b></td><td>action</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0DD0000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0FC8000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**River Jump** (shown in the menu's name table as "RIVER JUMP") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 195, and it is number 197 on the 220-game menu.

## Description
A two-player vertical game up a river. (From the [Furbtendulator](../Furbtendulator.md) screenshots; the game has not been documented in detail yet.)

## Background
The BootlegGames Wiki lists *River Jump* among the games of [Nice Code Software](../Nice_Code_Software.md).[^bgw] It describes the game as follows:
> Elmo (from *Sesame Street*) must cross the river when the shape he is standing on flows down the stream. This game appears to be a more advanced version of *Elmo's Shape Jump*; a minigame from the licensed Techno Source *Elmo's World* plug and play system.

*This entry was matched by name. Whether this record is exactly the version described has not been checked.*

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$0DD0` | PRG offset ÷ `$1000` → `$0DD0000` |
| 6-7 | `$0FC8` | CHR offset word → `$0FC8000` (2bpp) or `$1F90000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$01` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_195_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_195_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Action games*

[^bgw]: [Nice Code Software/8-bit plug & play console games (Q-S)](https://bootleggames.fandom.com/wiki/Nice_Code_Software/8-bit_plug_%26_play_console_games_(Q-S)#River_Jump), BootlegGames Wiki (text CC BY-SA 3.0).
