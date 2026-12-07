<table align="right"><tr><th colspan="2">Greedy</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_041_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>41</td></tr><tr><td><b>Menu</b></td><td>menu #29</td></tr><tr><td><b>Genre</b></td><td>action</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$1478000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$1470000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Greedy** (shown in the menu's name table as "GREEDY") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 41, and it is number 29 on the 220-game menu.

## Description
A snake game in a walled arena; the title shows a green snake. (From the [Furbtendulator](../Furbtendulator.md) screenshots; the game has not been documented in detail yet.)

## Background
The BootlegGames Wiki lists *Greedy (VT03)* as a version of *Greedy*, one of the games of [Nice Code Software](../Nice_Code_Software.md).[^bgw] It describes the original game and this version as follows:
> Originally produced for (and credited to) Power Joy Ltd. It is a Snake game where the snake's body is made of money bags. There are two distinct variants of Greedy: a multiplayer-focused version, and a single-player-only version.

*Greedy (VT03)*:
> A VT03 conversion; the graphics are completely redrawn in comparison to the original. The outer walls of the playfield are changed to a giant snake biting the scoreboard.

*This entry was matched by name. Whether this record is exactly the version described has not been checked.*

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$05` | CHR size bits (written to `$201A`) |
| 4-5 | `$1478` | PRG offset ÷ `$1000` → `$1478000` |
| 6-7 | `$0A38` | CHR offset word → `$0A38000` (2bpp) or `$1470000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_041_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_041_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Action games*

[^bgw]: [Nice Code Software/8-bit plug & play console games (G-L)](https://bootleggames.fandom.com/wiki/Nice_Code_Software/8-bit_plug_%26_play_console_games_(G-L)#Greedy_(VT03)), BootlegGames Wiki (text CC BY-SA 3.0).
