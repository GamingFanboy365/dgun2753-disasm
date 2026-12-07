<table align="right"><tr><th colspan="2">Ghost Palace</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_093_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>93</td></tr><tr><td><b>Menu</b></td><td>menu #77</td></tr><tr><td><b>Genre</b></td><td>maze</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$1780000</code> (16 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$16F0000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Ghost Palace** (shown in the menu's name table as "GHOST PALACE") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 93, and it is number 77 on the 220-game menu.

## Description
A maze game in a pink castle with green pipes. (From the [Furbtendulator](../Furbtendulator.md) screenshots; the game has not been documented in detail yet.)

## Background
The BootlegGames Wiki lists *Polar Bat* among the games of [Nice Code Software](../Nice_Code_Software.md).[^bgw] It describes the game as follows:
> The player controls a character that strongly resembles Kunio-kun, and must shoot upward at enemy flying along the screen. The player most also avoid icicles falling from the ceiling, and snowballs which roll out of the three open gates in the background.

*This entry was matched by name. Whether this record is exactly the version described has not been checked.*

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$05` | PRG size: 16 KiB (written to `$410B`) |
| 2 | `$05` | CHR size bits (written to `$201A`) |
| 4-5 | `$1780` | PRG offset ÷ `$1000` → `$1780000` |
| 6-7 | `$0B78` | CHR offset word → `$0B78000` (2bpp) or `$16F0000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_093_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_093_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Maze games*

[^bgw]: [Nice Code Software/8-bit plug & play console games (P)](https://bootleggames.fandom.com/wiki/Nice_Code_Software/8-bit_plug_%26_play_console_games_(P)#Polar_Bat), BootlegGames Wiki (text CC BY-SA 3.0).
