<table align="right"><tr><th colspan="2">Patternmaker</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_061_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>61</td></tr><tr><td><b>Menu</b></td><td>menu #49</td></tr><tr><td><b>Genre</b></td><td>puzzle</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$1568000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$1560000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Patternmaker** (shown in the menu's name table as "PATTERNMAKER") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 61, and it is number 49 on the 220-game menu.

## Description
A matching game with falling pieces in two glass tubes. (From the [Furbtendulator](../Furbtendulator.md) screenshots; the game has not been documented in detail yet.)

## Background
The BootlegGames Wiki lists *Patternmaker (VT03)* as a version of *Fruit Gift*, one of the games of [Nice Code Software](../Nice_Code_Software.md).[^bgw] It describes the original game and this version as follows:
> Originally produced for (and credited to) Power Joy Ltd. The player must launch fruits into the matching, scrolling fruit outlines on both sides of the screen. The player can rotate between fruits by pressing the down button.

*Patternmaker (VT03)*:
> A VT03 conversion of *Patternmaker*; the graphics are completely redrawn in comparison. In this variant, the player must match the top-half of colored wheels with the bottom.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$05` | CHR size bits (written to `$201A`) |
| 4-5 | `$1568` | PRG offset ÷ `$1000` → `$1568000` |
| 6-7 | `$0AB0` | CHR offset word → `$0AB0000` (2bpp) or `$1560000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_061_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_061_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Puzzle games*

[^bgw]: [Nice Code Software/8-bit plug & play console games (F)](https://bootleggames.fandom.com/wiki/Nice_Code_Software/8-bit_plug_%26_play_console_games_(F)#Patternmaker_(VT03)), BootlegGames Wiki (text CC BY-SA 3.0).
