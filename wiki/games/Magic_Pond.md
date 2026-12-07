<table align="right"><tr><th colspan="2">Magic Pond</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_102_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>102</td></tr><tr><td><b>Menu</b></td><td>menu #85</td></tr><tr><td><b>Genre</b></td><td>action</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$17B4000</code> (16 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$1720000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Magic Pond** (shown in the menu's name table as "MAGIC POND") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 102, and it is number 85 on the 220-game menu.

## Description
An underwater game in a pond; the title shows a shark. (From the [Furbtendulator](../Furbtendulator.md) screenshots; the game has not been documented in detail yet.)

## Background
The BootlegGames Wiki lists *Magic Pond (VT03)* as a version of *Antiquarium*, one of the games of [Nice Code Software](../Nice_Code_Software.md).[^bgw] It describes the original game and this version as follows:
> Fishing game with intentionally bizarre "fish" graphics, featuring characters like Batman and Arnold Schwarzenegger. The player can select from six kinds of "bait", including the likes of a Visa credit card, a cat, and a roll of toilet paper.

*Magic Pond (VT03)*:
> VT03 conversion of the *Magic Pond* variant with updated graphics and a title screen.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$05` | PRG size: 16 KiB (written to `$410B`) |
| 2 | `$05` | CHR size bits (written to `$201A`) |
| 4-5 | `$17B4` | PRG offset ÷ `$1000` → `$17B4000` |
| 6-7 | `$0B90` | CHR offset word → `$0B90000` (2bpp) or `$1720000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_102_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_102_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Action games*

[^bgw]: [Nice Code Software/8-bit plug & play console games (0-A)](https://bootleggames.fandom.com/wiki/Nice_Code_Software/8-bit_plug_%26_play_console_games_(0-A)#Magic_Pond_(VT03)), BootlegGames Wiki (text CC BY-SA 3.0).
