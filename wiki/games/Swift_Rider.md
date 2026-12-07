<table align="right"><tr><th colspan="2">Swift Rider</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_109_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>109</td></tr><tr><td><b>Menu</b></td><td>menu #92</td></tr><tr><td><b>Genre</b></td><td>racing</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$17E4000</code> (16 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$1750000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Swift Rider** (shown in the menu's name table as "SWIFT RIDER") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 109, and it is number 92 on the 220-game menu.

## Description
An overhead motorcycle race; the title reads "Swift Rider". (From the [Furbtendulator](../Furbtendulator.md) screenshots; the game has not been documented in detail yet.)

## Background
The BootlegGames Wiki lists *Swift Rider (VT03)* as a version of *Fly on Cloud*, one of the games of [Nice Code Software](../Nice_Code_Software.md).[^bgw] It describes the original game and this version as follows:
> A fast-paced racing game where the player must reach the end of the track. The player controls a ship flying through the clouds, collecting coins while avoiding obstacles (such as flying birds and thunder clouds).

*Swift Rider (VT03)*:
> A VT03 conversion; *Hot Speed*-based in gameplay, uses original graphics.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$05` | PRG size: 16 KiB (written to `$410B`) |
| 2 | `$05` | CHR size bits (written to `$201A`) |
| 4-5 | `$17E4` | PRG offset ÷ `$1000` → `$17E4000` |
| 6-7 | `$0BA8` | CHR offset word → `$0BA8000` (2bpp) or `$1750000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_109_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_109_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Racing games*

[^bgw]: [Nice Code Software/8-bit plug & play console games (F)](https://bootleggames.fandom.com/wiki/Nice_Code_Software/8-bit_plug_%26_play_console_games_(F)#Swift_Rider_(VT03)), BootlegGames Wiki (text CC BY-SA 3.0).
