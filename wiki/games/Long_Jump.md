<table align="right"><tr><th colspan="2">Long Jump</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_100_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>100</td></tr><tr><td><b>Menu</b></td><td>menu #83</td></tr><tr><td><b>Genre</b></td><td>sports</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$17AC000</code> (16 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$17A8000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Long Jump** (shown in the menu's name table as "LONG JUMP") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 100, and it is number 83 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the long jump starts straight away, without a title screen: a panda athlete stands at the start of a pink runway under a "LONG JUMP" banner, and the scoreboard shows "QUALIFY 05m50", rows for "1P" and "CPU", three tries and a "POWER" bar with a speed in cm/sec. Tapping A and B in turn makes the panda run and fills the power bar. Up makes it jump, and the angle shown at the bottom left rises while Up is held. Running past the take-off board without jumping gives "FOUL"; a jump that was too early landed short of the sand pit and was not counted. It shares its scoreboard with [Javelin](Javelin.md), [Shot Put](Shot_Put.md) and [Shoot](Shoot.md).

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$05` | PRG size: 16 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$17AC` | PRG offset ÷ `$1000` → `$17AC000` |
| 6-7 | `$0BD4` | CHR offset word → `$0BD4000` (2bpp) or `$17A8000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_100_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_100_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Sports games*
