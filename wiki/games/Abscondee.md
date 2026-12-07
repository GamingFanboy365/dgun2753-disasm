<table align="right"><tr><th colspan="2">Abscondee</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_018_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>18</td></tr><tr><td><b>Menu</b></td><td>menu #212</td></tr><tr><td><b>Genre</b></td><td>maze</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$1348000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$1340000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Abscondee** (shown in the menu's name table as "ABSCONDEE") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 18, and it is number 212 on the 220-game menu.

## Description
An overhead maze game in a stone dungeon. (From the [Furbtendulator](../Furbtendulator.md) screenshots; the game has not been documented in detail yet.)

## Background
The BootlegGames Wiki lists *Abscondee (VT03)* as a version of *Abscondee*, one of the games of [Nice Code Software](../Nice_Code_Software.md).[^bgw] It describes the original game and this version as follows:
> Originally produced for (and credited to) Power Joy Ltd. The player controls an alien, and must collect all of the colored balls in a maze, while avoiding hazards such as spinning blades and arrows. In each stage, the player must also hit a switch to open an exit door, leading to the next stage.

*Abscondee (VT03)*:
> A VT03 conversion; the graphics are completely redrawn in comparison to other versions. The player is changed to a boy who collects treasure chests.

*This entry was matched by name. Whether this record is exactly the version described has not been checked.*

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$05` | CHR size bits (written to `$201A`) |
| 4-5 | `$1348` | PRG offset ÷ `$1000` → `$1348000` |
| 6-7 | `$09A0` | CHR offset word → `$09A0000` (2bpp) or `$1340000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_018_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_018_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Maze games*

[^bgw]: [Nice Code Software/8-bit plug & play console games (0-A)](https://bootleggames.fandom.com/wiki/Nice_Code_Software/8-bit_plug_%26_play_console_games_(0-A)#Abscondee_(VT03)), BootlegGames Wiki (text CC BY-SA 3.0).
