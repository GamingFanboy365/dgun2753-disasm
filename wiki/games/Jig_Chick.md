<table align="right"><tr><th colspan="2">Jig Chick</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_048_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>48</td></tr><tr><td><b>Menu</b></td><td>menu #36</td></tr><tr><td><b>Genre</b></td><td>puzzle</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$14E0000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$14D8000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Jig Chick** (shown in the menu's name table as "JIG CHICK") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 48, and it is number 36 on the 220-game menu.

## Description
A block-placing puzzle game; the title shows a stack of 3-D cubes. (From the [Furbtendulator](../Furbtendulator.md) screenshots; the game has not been documented in detail yet.)

## Background
The BootlegGames Wiki lists *Jig Chick (VT03)* among the games of [Nice Code Software](../Nice_Code_Software.md).[^bgw] It describes the game as follows:
> A clone of *Q*bert*, likely modeled after the NES version. The player controls a chick, and must color all of the cubes red while avoiding falling bombs.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$05` | CHR size bits (written to `$201A`) |
| 4-5 | `$14E0` | PRG offset ÷ `$1000` → `$14E0000` |
| 6-7 | `$0A6C` | CHR offset word → `$0A6C000` (2bpp) or `$14D8000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_048_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_048_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Puzzle games*

[^bgw]: [Nice Code Software/8-bit plug & play console games (G-L)](https://bootleggames.fandom.com/wiki/Nice_Code_Software/8-bit_plug_%26_play_console_games_(G-L)#Jig_Chick_(VT03)), BootlegGames Wiki (text CC BY-SA 3.0).
