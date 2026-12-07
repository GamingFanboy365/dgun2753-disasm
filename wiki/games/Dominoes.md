<table align="right"><tr><th colspan="2">Dominoes</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_035_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>35</td></tr><tr><td><b>Menu</b></td><td>menu #23</td></tr><tr><td><b>Genre</b></td><td>board</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$1420000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$1418000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Dominoes** (shown in the menu's name table as "DOMINOES") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 35, and it is number 23 on the 220-game menu.

## Description
Dominoes against the computer. (From the [Furbtendulator](../Furbtendulator.md) screenshots; the game has not been documented in detail yet.)

## Background
The BootlegGames Wiki lists *Dominoes (VT03)* in the *Techno Source casual games* section of its page on [Nice Code Software](../Nice_Code_Software.md)'s casino and casual games.[^bgw]
It describes that group of games as follows:
> A series of casual games that were released on a few plug & play models by Techno Source in 2005. These include the "Hoyle Family TV Gaming System" (11-in-1) and the "Sudoku TV Gaming System" (6-in-1); an alternate "Hoyle TV Mahjong Plus Solitaire" console was also announced, but was seemingly canceled.

and this version:
> A VT03 conversion; based on the variant with no music. Features fully-redrawn graphics and adds a title screen.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$05` | CHR size bits (written to `$201A`) |
| 4-5 | `$1420` | PRG offset ÷ `$1000` → `$1420000` |
| 6-7 | `$0A0C` | CHR offset word → `$0A0C000` (2bpp) or `$1418000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_035_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_035_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Board games*

[^bgw]: [Nice Code Software/Casino and casual games](https://bootleggames.fandom.com/wiki/Nice_Code_Software/Casino_and_casual_games#Dominoes_(VT03)), BootlegGames Wiki (text CC BY-SA 3.0).
