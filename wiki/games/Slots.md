<table align="right"><tr><th colspan="2">Slots</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_071_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>71</td></tr><tr><td><b>Menu</b></td><td>menu #57</td></tr><tr><td><b>Genre</b></td><td>casino</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$15E8000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$1240000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Slots** (shown in the menu's name table as "SLOTS") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 71, and it is number 57 on the 220-game menu.

## Description
A slot machine. (From the [Furbtendulator](../Furbtendulator.md) screenshots; the game has not been documented in detail yet.)

## Background
The BootlegGames Wiki lists *Slots (Waixing, VT03)* in the *Techno Source casino games* section of its page on [Nice Code Software](../Nice_Code_Software.md)'s casino and casual games.[^bgw]
It describes that group of games as follows:
> A set of casino and card simulation games were released as part of a few plug and play systems sold by Techno Source between 2004 and 2005.

and this version:
> VT03-enhanced version of the "Play Vision"/"Fun Station" 8-bit version; graphics are given added colors/shading.

*This entry was matched by name. Whether this record is exactly the version described has not been checked.*

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$00` | CHR size bits (written to `$201A`) |
| 4-5 | `$15E8` | PRG offset ÷ `$1000` → `$15E8000` |
| 6-7 | `$0920` | CHR offset word → `$0920000` (2bpp) or `$1240000` (4bpp) |
| 8-9 | `$84` `$90` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_071_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_071_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Casino games*

[^bgw]: [Nice Code Software/Casino and casual games](https://bootleggames.fandom.com/wiki/Nice_Code_Software/Casino_and_casual_games#Slots_(Waixing,_VT03)), BootlegGames Wiki (text CC BY-SA 3.0).
