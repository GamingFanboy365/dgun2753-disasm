<table align="right"><tr><th colspan="2">High Jump</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_096_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>96</td></tr><tr><td><b>Menu</b></td><td>menu #80</td></tr><tr><td><b>Genre</b></td><td>sports</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$1790000</code> (16 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$178C000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**High Jump** (shown in the menu's name table as "HIGH JUMP") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 96, and it is number 80 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), this game has no title screen; it starts on the stadium screen used by the [Track and field games](../Track_and_field_games.md), with "QUALIFY 02m26", "1P" and "CPU", rows for the 1st, 2nd and 3rd "TRY", a "POWER" bar in cm/sec and a "HIGH JUMP" banner. The athlete is a panda on a pink run-up track, with an angle box reading "90°". Tapping A quickly makes the panda run toward the bar while the POWER figure rises (to 1459 cm/sec in one test). In that test the panda ran into the bar without jumping, the try was marked "FOUL" and the game moved on to the "2nd TRY". Holding Up near the bar makes the panda take off, as in [Javelin](Javelin.md) and [Long Jump](Long_Jump.md): while Up is held the angle box counts down from 90° (to 74°, 60° and 40° after holds of about 8, 15 and 25 frames), and the panda leaps at that angle. Every jump in these tests still ended in a "FOUL", so what makes a valid jump was not worked out.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$05` | PRG size: 16 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$1790` | PRG offset ÷ `$1000` → `$1790000` |
| 6-7 | `$0BC6` | CHR offset word → `$0BC6000` (2bpp) or `$178C000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_096_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_096_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Sports games*
