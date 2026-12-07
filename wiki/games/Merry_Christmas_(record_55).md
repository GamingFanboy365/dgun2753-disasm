''For the other game named Merry Christmas, see [Merry Christmas (record 3)](Merry_Christmas_%28record_3%29.md).''

<table align="right"><tr><th colspan="2">Merry Christmas</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_055_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>55</td></tr><tr><td><b>Menu</b></td><td>menu #43</td></tr><tr><td><b>Genre</b></td><td>action</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$1520000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$1518000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Merry Christmas** (shown in the menu's name table as "MERRY CHRISTMAS") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 55, and it is number 43 on the 220-game menu.

## Description
A Christmas game with a sleigh on a board of trees and presents; the title shows Santa. (From the [Furbtendulator](../Furbtendulator.md) screenshots; the game has not been documented in detail yet.)

## Background
The BootlegGames Wiki lists *Merry Christmas (VT03)* as a version of *Pizza Boy*, one of the games of [Nice Code Software](../Nice_Code_Software.md).[^bgw] It describes the original game and this version as follows:
> Originally produced for (and credited to) Power Joy Ltd. The player controls a pizza delivery guy, and must deliver pizzas to customers while navigating a maze. Uses a rendition of the *Clu Clu Land* theme.

*Merry Christmas (VT03)*:
> A VT03 conversion; changes the player to Santa Claus delivering presents to children. The music is changed and all sound effects are removed.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$05` | CHR size bits (written to `$201A`) |
| 4-5 | `$1520` | PRG offset ÷ `$1000` → `$1520000` |
| 6-7 | `$0A8C` | CHR offset word → `$0A8C000` (2bpp) or `$1518000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_055_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_055_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Action games*

[^bgw]: [Nice Code Software/8-bit plug & play console games (P)](https://bootleggames.fandom.com/wiki/Nice_Code_Software/8-bit_plug_%26_play_console_games_(P)#Merry_Christmas_(VT03)), BootlegGames Wiki (text CC BY-SA 3.0).
