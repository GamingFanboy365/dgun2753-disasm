<table align="right"><tr><th colspan="2">Difference</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_156_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>156</td></tr><tr><td><b>Menu</b></td><td>menu #117</td></tr><tr><td><b>Genre</b></td><td>puzzle</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0C88000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0EC4000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Difference** (shown in the menu's name table as "DIFFERENCE") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 156, and it is number 117 on the 220-game menu.

## Description
Spot the difference between two pictures. (From the [Furbtendulator](../Furbtendulator.md) screenshots; the game has not been documented in detail yet.)

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$05` | CHR size bits (written to `$201A`) |
| 4-5 | `$0C88` | PRG offset ÷ `$1000` → `$0C88000` |
| 6-7 | `$0EC4` | CHR offset word → `$0EC4000` (2bpp) or `$1D88000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$01` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_156_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_156_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Puzzle games*
