<table align="right"><tr><th colspan="2">Balloon Labyrinth</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_025_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>25</td></tr><tr><td><b>Menu</b></td><td>menu #14</td></tr><tr><td><b>Genre</b></td><td>maze</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$13A8000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$13A0000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Balloon Labyrinth** (shown in the menu's name table as "BALLOON LABYRINTH") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 25, and it is number 14 on the 220-game menu.

## Description
A maze game; the title shows a bear holding balloons. (From the [Furbtendulator](../Furbtendulator.md) screenshots; the game has not been documented in detail yet.)

## Background
The BootlegGames Wiki lists *Balloon Labyrinth (VT03)* as a version of *Hallihoo*, one of the games of [Nice Code Software](../Nice_Code_Software.md).[^bgw] It describes the original game and this version as follows:
> A game where the player controls a blue flying creature (possibly an owl) that has to collect all of the bells in the level while passing through obstacles. When all bells are collected, an exit staircase opens that leads to the next level.

*Balloon Labyrinth (VT03)*:
> A VT03 conversion; the graphics are completely redrawn in comparison to other versions. The player is changed to a white puppy in an orange dress, who collects heart-shaped balloons.

*This entry was matched by name. Whether this record is exactly the version described has not been checked.*

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$05` | CHR size bits (written to `$201A`) |
| 4-5 | `$13A8` | PRG offset ÷ `$1000` → `$13A8000` |
| 6-7 | `$09D0` | CHR offset word → `$09D0000` (2bpp) or `$13A0000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_025_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_025_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Maze games*

[^bgw]: [Nice Code Software/8-bit plug & play console games (G-L)](https://bootleggames.fandom.com/wiki/Nice_Code_Software/8-bit_plug_%26_play_console_games_(G-L)#Balloon_Labyrinth_(VT03)), BootlegGames Wiki (text CC BY-SA 3.0).
