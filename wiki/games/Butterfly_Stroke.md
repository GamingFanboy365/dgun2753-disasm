<table align="right"><tr><th colspan="2">Butterfly Stroke</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_027_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>27</td></tr><tr><td><b>Menu</b></td><td>menu #16</td></tr><tr><td><b>Genre</b></td><td>sports</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$13C0000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$1100000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Butterfly Stroke** (shown in the menu's name table as "BUTTERFLY STROKE") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 27, and it is number 16 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the game starts straight away with two swimmers on starting blocks beside two lanes, under the banner "100METER BUTTERFLY", with the "CPU" swimmer in the upper lane and the player ("1UP") in the lower one. The scoreboard shows "QUALIFY 14sec00", a race clock, and a power bar and a row of hearts for each swimmer. It works like [Breast Stroke](Breast_Stroke.md): the player's swimmer stays on the block until Up is pressed to dive. In the water, pressing A and B in turn makes the player swim and fills the power bar. Markers on the lane rope count the distance in 5 m steps. See also [Back Stroke](Back_Stroke.md).

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$04` | CHR size bits (written to `$201A`) |
| 4-5 | `$13C0` | PRG offset ÷ `$1000` → `$13C0000` |
| 6-7 | `$0880` | CHR offset word → `$0880000` (2bpp) or `$1100000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_027_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_027_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Sports games*
