<table align="right"><tr><th colspan="2">Crystal</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_088_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>88</td></tr><tr><td><b>Menu</b></td><td>menu #72</td></tr><tr><td><b>Genre</b></td><td>action</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$1768000</code> (16 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$16C8000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Crystal** (shown in the menu's name table as "CRYSTAL") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 88, and it is number 72 on the 220-game menu.

## Description
A digging game through brown rock; the title shows a miner. (From the [Furbtendulator](../Furbtendulator.md) screenshots; the game has not been documented in detail yet.)

## Background
The BootlegGames Wiki lists *Crystal (VT03)* as a version of *Pathway*, one of the games of [Nice Code Software](../Nice_Code_Software.md).[^bgw] It describes the original game and this version as follows:
> The player controls a girl, and must find a path to move across the field without getting stuck. For every move taken, a grass tile is dug up (which the game describes as digging up crops); the player is blocked from stepping on any already-dug up areas.

*Crystal (VT03)*:
> A VT03 conversion featuring a miner that digs up crystals. Credited to Power Joy Ltd.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$05` | PRG size: 16 KiB (written to `$410B`) |
| 2 | `$05` | CHR size bits (written to `$201A`) |
| 4-5 | `$1768` | PRG offset ÷ `$1000` → `$1768000` |
| 6-7 | `$0B64` | CHR offset word → `$0B64000` (2bpp) or `$16C8000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_088_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_088_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Action games*

[^bgw]: [Nice Code Software/8-bit plug & play console games (P)](https://bootleggames.fandom.com/wiki/Nice_Code_Software/8-bit_plug_%26_play_console_games_(P)#Crystal_(VT03)), BootlegGames Wiki (text CC BY-SA 3.0).
