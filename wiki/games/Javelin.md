<table align="right"><tr><th colspan="2">Javelin</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_099_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>99</td></tr><tr><td><b>Menu</b></td><td>menu #82</td></tr><tr><td><b>Genre</b></td><td>sports</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$17A4000</code> (16 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$17A0000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Javelin** (shown in the menu's name table as "JAVELIN") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 99, and it is number 82 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the javelin event starts straight away, without a title screen: a panda athlete stands on a pink runway under a "JAVELIN THROW" banner, with a crowd of pandas behind. The scoreboard at the top shows a qualifying distance ("QUALIFY 85m00"), rows for "1P" and "CPU", three tries, and a "POWER" bar with a speed in cm/sec. Tapping A and B in turn makes the panda run and fills the power bar. Holding Up throws the javelin, and the angle shown at the bottom left rises while Up is held (from 20° up to 70°). Running past the line without throwing gives "FOUL", and the game then moves on to the "2nd TRY". It is one of a set of track-and-field games with the same scoreboard, with [Long Jump](Long_Jump.md), [Shot Put](Shot_Put.md) and [Shoot](Shoot.md).

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$05` | PRG size: 16 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$17A4` | PRG offset ÷ `$1000` → `$17A4000` |
| 6-7 | `$0BD0` | CHR offset word → `$0BD0000` (2bpp) or `$17A0000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_099_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_099_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Sports games*
