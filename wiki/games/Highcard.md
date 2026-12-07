<table align="right"><tr><th colspan="2">Highcard</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_173_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>173</td></tr><tr><td><b>Menu</b></td><td>menu #133</td></tr><tr><td><b>Genre</b></td><td>cards</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0D20000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0F90000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Highcard** (shown in the menu's name table as "HIGHCARD") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 173, and it is number 133 on the 220-game menu.

## Description
High Card, a war-style card game for up to four players. (From the [Furbtendulator](../Furbtendulator.md) screenshots; the game has not been documented in detail yet.)

## Background
The BootlegGames Wiki lists *High Card* in the *Techno Source casual games* section of its page on [Nice Code Software](../Nice_Code_Software.md)'s casino and casual games.[^bgw]
It describes that group of games as follows:
> A series of casual games that were released on a few plug & play models by Techno Source in 2005. These include the "Hoyle Family TV Gaming System" (11-in-1) and the "Sudoku TV Gaming System" (6-in-1); an alternate "Hoyle TV Mahjong Plus Solitaire" console was also announced, but was seemingly canceled.

and this version:
> Reuses graphics from *Hit-Mouse*/*Toad in the Hole*, with each player having three mice that get knocked down by a hammer upon losing a round.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$0D20` | PRG offset ÷ `$1000` → `$0D20000` |
| 6-7 | `$0F90` | CHR offset word → `$0F90000` (2bpp) or `$1F20000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_173_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_173_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Card games*

[^bgw]: [Nice Code Software/Casino and casual games](https://bootleggames.fandom.com/wiki/Nice_Code_Software/Casino_and_casual_games#High_Card), BootlegGames Wiki (text CC BY-SA 3.0).
