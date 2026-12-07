<table align="right"><tr><th colspan="2">Back Gammon</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_023_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>23</td></tr><tr><td><b>Menu</b></td><td>menu #12</td></tr><tr><td><b>Genre</b></td><td>board</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$1390000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$1388000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Back Gammon** (shown in the menu's name table as "BACK GAMMON") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 23, and it is number 12 on the 220-game menu.

## Description
Backgammon against the computer. (From the [Furbtendulator](../Furbtendulator.md) screenshots; the game has not been documented in detail yet.)

## Background
The BootlegGames Wiki lists *Backgammon (VT03)* in the *Techno Source casual games* section of its page on [Nice Code Software](../Nice_Code_Software.md)'s casino and casual games.[^bgw]
It describes that group of games as follows:
> A series of casual games that were released on a few plug & play models by Techno Source in 2005. These include the "Hoyle Family TV Gaming System" (11-in-1) and the "Sudoku TV Gaming System" (6-in-1); an alternate "Hoyle TV Mahjong Plus Solitaire" console was also announced, but was seemingly canceled.

and this version:
> A VT03 conversion; based on the variant with no music. Features fully-redrawn graphics and an updated title screen.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$05` | CHR size bits (written to `$201A`) |
| 4-5 | `$1390` | PRG offset ÷ `$1000` → `$1390000` |
| 6-7 | `$09C4` | CHR offset word → `$09C4000` (2bpp) or `$1388000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_023_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_023_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Board games*

[^bgw]: [Nice Code Software/Casino and casual games](https://bootleggames.fandom.com/wiki/Nice_Code_Software/Casino_and_casual_games#Backgammon_(VT03)), BootlegGames Wiki (text CC BY-SA 3.0).
