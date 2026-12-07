<table align="right"><tr><th colspan="2">Octopus</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_059_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>59</td></tr><tr><td><b>Menu</b></td><td>menu #47</td></tr><tr><td><b>Genre</b></td><td>maze</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$1548000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$12C0000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Octopus** (shown in the menu's name table as "OCTOPUS") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 59, and it is number 47 on the 220-game menu.

## Description
A maze game with an octopus on a blue board. (From the [Furbtendulator](../Furbtendulator.md) screenshots; the game has not been documented in detail yet.)

## Background
The BootlegGames Wiki lists *Octopus* among the games of [Nice Code Software](../Nice_Code_Software.md).[^bgw] It describes the game as follows:
> Clone of "Too Cool!" from the PC game *The Little Mermaid II: Return to the Sea*; the graphics are closely modeled after the original. The player must collect coins scattered throughout a maze in order to unfreeze and collect a trident in the center of the screen.

*This entry was matched by name. Whether this record is exactly the version described has not been checked.*

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$04` | CHR size bits (written to `$201A`) |
| 4-5 | `$1548` | PRG offset ÷ `$1000` → `$1548000` |
| 6-7 | `$0960` | CHR offset word → `$0960000` (2bpp) or `$12C0000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_059_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_059_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Maze games*

[^bgw]: [Nice Code Software/8-bit plug & play console games (M-O)](https://bootleggames.fandom.com/wiki/Nice_Code_Software/8-bit_plug_%26_play_console_games_(M-O)#Octopus), BootlegGames Wiki (text CC BY-SA 3.0).
