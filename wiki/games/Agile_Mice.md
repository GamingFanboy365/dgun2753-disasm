<table align="right"><tr><th colspan="2">Agile Mice</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_019_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>19</td></tr><tr><td><b>Menu</b></td><td>menu #213</td></tr><tr><td><b>Genre</b></td><td>maze</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$1358000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$1350000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Agile Mice** (shown in the menu's name table as "AGILE MICE") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 19, and it is number 213 on the 220-game menu.

## Description
A two-player overhead maze game on a red board with fire hazards. (From the [Furbtendulator](../Furbtendulator.md) screenshots; the game has not been documented in detail yet.)

## Background
The BootlegGames Wiki lists *Agile Mice (VT03)* as a version of *Mowing*, one of the games of [Nice Code Software](../Nice_Code_Software.md).[^bgw] It describes the original game and this version as follows:
> Originally produced for (and credited to) Power Joy Ltd. The player controls a lawn mower, and must fully mow every inch of the lawn. The player must avoid running into a bulldog (which is actually Muttley from *Wacky Races*), who defeats the player upon contact; as well as moles that spring up from beneath the ground.

*Agile Mice (VT03)*:
> A VT03 conversion; the graphics are completely redrawn in comparison to other versions. The player is changed to a purple mouse with a wagon behind him, collecting colored gems; Muttley is changed to a red duck.

*This entry was matched by name. Whether this record is exactly the version described has not been checked.*

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$05` | CHR size bits (written to `$201A`) |
| 4-5 | `$1358` | PRG offset ÷ `$1000` → `$1358000` |
| 6-7 | `$09A8` | CHR offset word → `$09A8000` (2bpp) or `$1350000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_019_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_019_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Maze games*

[^bgw]: [Nice Code Software/8-bit plug & play console games (M-O)](https://bootleggames.fandom.com/wiki/Nice_Code_Software/8-bit_plug_%26_play_console_games_(M-O)#Agile_Mice_(VT03)), BootlegGames Wiki (text CC BY-SA 3.0).
