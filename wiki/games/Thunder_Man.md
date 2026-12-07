<table align="right"><tr><th colspan="2">Thunder Man</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_006_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>6</td></tr><tr><td><b>Menu</b></td><td>menu #4</td></tr><tr><td><b>Genre</b></td><td>action</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$1020000</code> (128 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$1060000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Thunder Man** (shown in the menu's name table as "THUNDER MAN") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 6, and it is number 4 on the 220-game menu.

## Description
A side-scrolling action game in a night-time city; the title shows a hero in a green headband. (From the [Furbtendulator](../Furbtendulator.md) screenshots; the game has not been documented in detail yet.)

## Background
The BootlegGames Wiki lists *Thunder Man (VT03)* as a version of *Justice*, one of the games of [Nice Code Software](../Nice_Code_Software.md).[^bgw] It describes the original game and this version as follows:
> A clone of the *Batman* NES game. The player controls a character resembling the Green Lantern, who can beat enemies up, collect power-ups, and jump on platforms to complete the level.

*Thunder Man (VT03)*:
> A VT03 conversion; the graphics are completely redrawn in comparison to the original. The level design is also much more simplistic.

*This entry was matched by name. Whether this record is exactly the version described has not been checked.*

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$02` | PRG size: 128 KiB (written to `$410B`) |
| 2 | `$02` | CHR size bits (written to `$201A`) |
| 4-5 | `$1020` | PRG offset ÷ `$1000` → `$1020000` |
| 6-7 | `$0830` | CHR offset word → `$0830000` (2bpp) or `$1060000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_006_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_006_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Action games*

[^bgw]: [Nice Code Software/8-bit plug & play console games (G-L)](https://bootleggames.fandom.com/wiki/Nice_Code_Software/8-bit_plug_%26_play_console_games_(G-L)#Thunder_Man_(VT03)), BootlegGames Wiki (text CC BY-SA 3.0).
