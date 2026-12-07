<table align="right"><tr><th colspan="2">Assart</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_216_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>216</td></tr><tr><td><b>Menu</b></td><td>menu #173</td></tr><tr><td><b>Genre</b></td><td>puzzle</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0E8C000</code> (16 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0F34000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Assart** (shown in the menu's name table as "ASSART") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 216, and it is number 173 on the 220-game menu.

## Description
A tile game on a board of shells. (From the [Furbtendulator](../Furbtendulator.md) screenshots; the game has not been documented in detail yet.)

## Background
The BootlegGames Wiki lists *Pathway* among the games of [Nice Code Software](../Nice_Code_Software.md).[^bgw] It describes the game as follows:
> The player controls a girl, and must find a path to move across the field without getting stuck. For every move taken, a grass tile is dug up (which the game describes as digging up crops); the player is blocked from stepping on any already-dug up areas.

*This entry was matched by name. Whether this record is exactly the version described has not been checked.*

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$05` | PRG size: 16 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$0E8C` | PRG offset ÷ `$1000` → `$0E8C000` |
| 6-7 | `$0F34` | CHR offset word → `$0F34000` (2bpp) or `$1E68000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_216_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_216_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Puzzle games*

[^bgw]: [Nice Code Software/8-bit plug & play console games (P)](https://bootleggames.fandom.com/wiki/Nice_Code_Software/8-bit_plug_%26_play_console_games_(P)#Pathway), BootlegGames Wiki (text CC BY-SA 3.0).
