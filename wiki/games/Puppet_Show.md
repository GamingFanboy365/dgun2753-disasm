<table align="right"><tr><th colspan="2">Puppet Show</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_065_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>65</td></tr><tr><td><b>Menu</b></td><td>menu #53</td></tr><tr><td><b>Genre</b></td><td>puzzle</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$15A0000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$1598000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Puppet Show** (shown in the menu's name table as "PUPPET SHOW") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 65, and it is number 53 on the 220-game menu.

## Description
A two-player tile-matching game between two puppets. (From the [Furbtendulator](../Furbtendulator.md) screenshots; the game has not been documented in detail yet.)

## Background
The BootlegGames Wiki lists *Puppet Show (VT03)* as a version of *Fling Ball*, one of the games of [Nice Code Software](../Nice_Code_Software.md).[^bgw] It describes the original game and this version as follows:
> Originally produced for (and credited to) Power Joy Ltd. The game plays similarly to a soccer goalkeeping game, with a very different graphical theme. The player and the CPU alternate turns between a tank at the bottom of the screen, and a robot guarding a wall.

*Puppet Show (VT03)*:
> A VT03 conversion of *Fling Ball*; most of the graphics are completely redrawn in comparison (though the wall icons are only given added colors/shading).

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$05` | CHR size bits (written to `$201A`) |
| 4-5 | `$15A0` | PRG offset ÷ `$1000` → `$15A0000` |
| 6-7 | `$0ACC` | CHR offset word → `$0ACC000` (2bpp) or `$1598000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_065_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_065_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Puzzle games*

[^bgw]: [Nice Code Software/8-bit plug & play console games (F)](https://bootleggames.fandom.com/wiki/Nice_Code_Software/8-bit_plug_%26_play_console_games_(F)#Puppet_Show_(VT03)), BootlegGames Wiki (text CC BY-SA 3.0).
