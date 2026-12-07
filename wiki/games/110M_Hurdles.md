<table align="right"><tr><th colspan="2">110M Hurdles</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_105_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>105</td></tr><tr><td><b>Menu</b></td><td>menu #88</td></tr><tr><td><b>Genre</b></td><td>sports</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$17C8000</code> (16 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$17C4000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**110M Hurdles** (shown in the menu's name table as "110M HURDLES") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 105, and it is number 88 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the game starts straight away on the same two-lane track as [100M Dash](100M_Dash.md), with the "CPU" runner on top, the player ("1P") below, and hurdles in both lanes. The scoreboard reads "QUALIFY 15sec50" and shows a race clock and each runner's speed in cm/sec. As in the dash, pressing A and B in turn after the start lights makes the player run. The CPU runner clears its hurdles. Running with A and B alone, the player ran into a hurdle and fell, and by about ten seconds into the race was down to 68 cm/sec. In the same run with Up tapped about twice a second, the player stayed on their feet and was still running at 1130 cm/sec, further along the track, so Up appears to be the jump; holding Up instead of tapping it did not work in an earlier test.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$05` | PRG size: 16 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$17C8` | PRG offset ÷ `$1000` → `$17C8000` |
| 6-7 | `$0BE2` | CHR offset word → `$0BE2000` (2bpp) or `$17C4000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_105_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_105_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Sports games*
