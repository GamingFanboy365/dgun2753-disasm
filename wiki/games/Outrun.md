<table align="right"><tr><th colspan="2">Outrun</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_060_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>60</td></tr><tr><td><b>Menu</b></td><td>menu #48</td></tr><tr><td><b>Genre</b></td><td>action</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$1558000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$1550000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Outrun** (shown in the menu's name table as "OUTRUN") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 60, and it is number 48 on the 220-game menu.

## Description
A frog-crossing game: dodge traffic and ride logs across a river; the title shows a boy climbing out of a window. (From the [Furbtendulator](../Furbtendulator.md) screenshots; the game has not been documented in detail yet.)

## Background
The BootlegGames Wiki lists *Out Run (VT03)* among the games of [Nice Code Software](../Nice_Code_Software.md).[^bgw] It describes the game as follows:
> A game similar to *Frogger* (although not a direct clone). The player has six men imprisoned at the top of the screen, who must reach the bottom of the screen and escape on a raft.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$05` | CHR size bits (written to `$201A`) |
| 4-5 | `$1558` | PRG offset ÷ `$1000` → `$1558000` |
| 6-7 | `$0AA8` | CHR offset word → `$0AA8000` (2bpp) or `$1550000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_060_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_060_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Action games*

[^bgw]: [Nice Code Software/8-bit plug & play console games (M-O)](https://bootleggames.fandom.com/wiki/Nice_Code_Software/8-bit_plug_%26_play_console_games_(M-O)#Out_Run_(VT03)), BootlegGames Wiki (text CC BY-SA 3.0).
