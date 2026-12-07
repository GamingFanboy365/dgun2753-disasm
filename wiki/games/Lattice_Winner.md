<table align="right"><tr><th colspan="2">Lattice Winner</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_178_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>178</td></tr><tr><td><b>Menu</b></td><td>menu #137</td></tr><tr><td><b>Genre</b></td><td>puzzle</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0D48000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0F9E000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Lattice Winner** (shown in the menu's name table as "LATTICE WINNER") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 178, and it is number 137 on the 220-game menu.

## Description
A grid puzzle on a blue background. (From the [Furbtendulator](../Furbtendulator.md) screenshots; the game has not been documented in detail yet.)

## Background
The BootlegGames Wiki lists *Lattice Winner* in the *Excalibur casual games* section of its page on [Nice Code Software](../Nice_Code_Software.md)'s casino and casual games.[^bgw]
It describes that group of games as follows:
> A set of ten casual games that were released on the "Excalibur Family Fun" 10-in-1 plug & play (also sold as just "Excalibur Family"). Each game opens with a menu allowing the player to enter their name and choose various options (e.g. difficulty levels and card backing designs).

and this version:
> Features completely different graphics than the original version. The options menu is removed, instead featuring a title screen that retains the player select option.

*This entry was matched by name. Whether this record is exactly the version described has not been checked.*

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$0D48` | PRG offset ÷ `$1000` → `$0D48000` |
| 6-7 | `$0F9E` | CHR offset word → `$0F9E000` (2bpp) or `$1F3C000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_178_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_178_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Puzzle games*

[^bgw]: [Nice Code Software/Casino and casual games](https://bootleggames.fandom.com/wiki/Nice_Code_Software/Casino_and_casual_games#Lattice_Winner), BootlegGames Wiki (text CC BY-SA 3.0).
