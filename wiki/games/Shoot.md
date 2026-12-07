<table align="right"><tr><th colspan="2">Shoot</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_107_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>107</td></tr><tr><td><b>Menu</b></td><td>menu #90</td></tr><tr><td><b>Genre</b></td><td>sports</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$17D4000</code> (16 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$17D0000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Shoot** (shown in the menu's name table as "SHOOT") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 107, and it is number 90 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the shooting event starts straight away, without a title screen, on a green range with trees and hills. A panda with a gun stands at the bottom of the screen, and red square targets move across the range. The scoreboard shows "QUALIFY 3500", rows for "1P" and "CPU" and three tries, and a clock at the bottom right counts down. Left and Right turned the panda's gun, and A fired; hitting a target added 100 points. It shares its scoreboard with [Javelin](Javelin.md), [Long Jump](Long_Jump.md) and [Shot Put](Shot_Put.md).

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$05` | PRG size: 16 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$17D4` | PRG offset ÷ `$1000` → `$17D4000` |
| 6-7 | `$0BE8` | CHR offset word → `$0BE8000` (2bpp) or `$17D0000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_107_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_107_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Sports games*
