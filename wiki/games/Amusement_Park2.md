<table align="right"><tr><th colspan="2">Amusement Park2</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_021_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>21</td></tr><tr><td><b>Menu</b></td><td>menu #11</td></tr><tr><td><b>Genre</b></td><td>platform</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$1370000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$1368000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Amusement Park2** (shown in the menu's name table as "AMUSEMENT PARK2") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 21, and it is number 11 on the 220-game menu.

## Description
An amusement-park platformer; the player rides a balloon past floating rings. (From the [Furbtendulator](../Furbtendulator.md) screenshots; the game has not been documented in detail yet.)

## Background
The BootlegGames Wiki lists *Amusement Park 2 (VT03)* among the games of [Nice Code Software](../Nice_Code_Software.md).[^bgw] It describes the game as follows:
> Likely intended to be the sequel to *Jumping Kid*; it is further cloned from *Circus Charlie*. In the first level, the player controls a dog who must jump through fire hoops while avoiding lightning that shoots across ground.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$05` | CHR size bits (written to `$201A`) |
| 4-5 | `$1370` | PRG offset ÷ `$1000` → `$1370000` |
| 6-7 | `$09B4` | CHR offset word → `$09B4000` (2bpp) or `$1368000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_021_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_021_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Platform games*

[^bgw]: [Nice Code Software/8-bit plug & play console games (0-A)](https://bootleggames.fandom.com/wiki/Nice_Code_Software/8-bit_plug_%26_play_console_games_(0-A)#Amusement_Park_2_(VT03)), BootlegGames Wiki (text CC BY-SA 3.0).
