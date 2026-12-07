<table align="right"><tr><th colspan="2">Homing Chicken</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_045_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>45</td></tr><tr><td><b>Menu</b></td><td>menu #33</td></tr><tr><td><b>Genre</b></td><td>maze</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$14A8000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$14A0000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Homing Chicken** (shown in the menu's name table as "HOMING CHICKEN") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 45, and it is number 33 on the 220-game menu.

## Description
An overhead maze game; the title shows a chicken. (From the [Furbtendulator](../Furbtendulator.md) screenshots; the game has not been documented in detail yet.)

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$05` | CHR size bits (written to `$201A`) |
| 4-5 | `$14A8` | PRG offset ÷ `$1000` → `$14A8000` |
| 6-7 | `$0A50` | CHR offset word → `$0A50000` (2bpp) or `$14A0000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_045_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_045_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Maze games*
