<table align="right"><tr><th colspan="2">100M Dash</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_104_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>104</td></tr><tr><td><b>Menu</b></td><td>menu #87</td></tr><tr><td><b>Genre</b></td><td>sports</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$17C0000</code> (16 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$17BC000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**100M Dash** (shown in the menu's name table as "100M DASH") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 104, and it is number 87 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the game has no title screen and goes straight to a two-lane race, with a "CPU" runner in the upper lane and the player ("1P") in the lower lane. The scoreboard at the top shows "QUALIFY 14sec00", a race clock, and each runner's speed in cm/sec. Three lights count down the start, and pressing buttons too early appears to cause a false start, because the race restarted each time. After the start, pressing A and B in turn makes the player run, and the speed reading rises to about 1400–1500 cm/sec. In the test run the player finished in 11:02 against the CPU's 10:98, inside the qualifying time, and a new race then began. [110M Hurdles](110M_Hurdles.md) uses the same track and scoreboard.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$05` | PRG size: 16 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$17C0` | PRG offset ÷ `$1000` → `$17C0000` |
| 6-7 | `$0BDE` | CHR offset word → `$0BDE000` (2bpp) or `$17BC000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_104_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_104_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Sports games*
