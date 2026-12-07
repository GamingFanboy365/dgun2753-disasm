<table align="right"><tr><th colspan="2">Back Stroke</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_024_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>24</td></tr><tr><td><b>Menu</b></td><td>menu #13</td></tr><tr><td><b>Genre</b></td><td>sports</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$1398000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$10C0000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Back Stroke** (shown in the menu's name table as "BACK STROKE") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 24, and it is number 13 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the game starts straight away with a side view of two lanes under the banner "100METER BACKSTROKE", with the "CPU" swimmer in the upper lane and the player ("1P") in the lower one. The scoreboard shows "QUALIFY 14sec00", a race clock, and a power bar and a row of hearts for each swimmer. Both swimmers start in the water. Pressing A and B in turn makes the player swim and fills the power bar. Markers on the lane rope count the distance in 5 m steps, and the pool appears to be 50 m long, so the race includes a turn at the far wall. [Breast Stroke](Breast_Stroke.md) and [Butterfly Stroke](Butterfly_Stroke.md) use the same setup.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$04` | CHR size bits (written to `$201A`) |
| 4-5 | `$1398` | PRG offset ÷ `$1000` → `$1398000` |
| 6-7 | `$0860` | CHR offset word → `$0860000` (2bpp) or `$10C0000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_024_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_024_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Sports games*
