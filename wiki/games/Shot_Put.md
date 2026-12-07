<table align="right"><tr><th colspan="2">Shot Put</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_108_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>108</td></tr><tr><td><b>Menu</b></td><td>menu #91</td></tr><tr><td><b>Genre</b></td><td>sports</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$17DC000</code> (16 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$17D8000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Shot Put** (shown in the menu's name table as "SHOT PUT") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 108, and it is number 91 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the shot put starts straight away, without a title screen: a panda athlete stands in a throwing circle under a "SHOT PUT" banner, and the scoreboard shows "QUALIFY 15m57", rows for "1P" and "CPU", three tries and a "POWER" bar. Tapping A and B in turn fills the power bar. After a short press of Right, holding Up threw the shot, and the angle shown at the bottom left rose while Up was held (from 20° to 70°); one throw went 08m06, short of the qualifying mark. Holding Right for longer gave a "FOUL". It shares its scoreboard with [Javelin](Javelin.md), [Long Jump](Long_Jump.md) and [Shoot](Shoot.md).

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$05` | PRG size: 16 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$17DC` | PRG offset ÷ `$1000` → `$17DC000` |
| 6-7 | `$0BEC` | CHR offset word → `$0BEC000` (2bpp) or `$17D8000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_108_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_108_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Sports games*
