<table align="right"><tr><th colspan="2">Panzer Attack</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_240_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>240</td></tr><tr><td><b>Menu</b></td><td>menu #205</td></tr><tr><td><b>Genre</b></td><td>shooter</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0F00000</code> (16 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0FB4000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Panzer Attack** (shown in the menu's name table as "PANZER ATTACK") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 240, and it is number 205 on the 220-game menu.

## Description
A vertical tank shooter through a desert. (From the [Furbtendulator](../Furbtendulator.md) screenshots; the game has not been documented in detail yet.)

## Background
The BootlegGames Wiki lists *Panzer Attack* as a version of *The Archer*, one of the games of [Nice Code Software](../Nice_Code_Software.md).[^bgw] It describes the original game and this version as follows:
> The player controls an archer who heavily resembles Green Arrow, and has to shoot at goblins from below. The goblins hover over two open gates in the background, which drop rolling spiked obstacles.

*Panzer Attack*:
> Changes the graphics to appear in a top-down angle, with the player controlling a tank and destroying military bases. This variant does not feature rolling obstacles or the bat-winged demons; instead only featuring downward projectiles.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$05` | PRG size: 16 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$0F00` | PRG offset ÷ `$1000` → `$0F00000` |
| 6-7 | `$0FB4` | CHR offset word → `$0FB4000` (2bpp) or `$1F68000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_240_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_240_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Shooting games*

[^bgw]: [Nice Code Software/8-bit plug & play console games (0-A)](https://bootleggames.fandom.com/wiki/Nice_Code_Software/8-bit_plug_%26_play_console_games_(0-A)#Panzer_Attack), BootlegGames Wiki (text CC BY-SA 3.0).
