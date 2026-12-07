<table align="right"><tr><th colspan="2">Swing</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_077_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>77</td></tr><tr><td><b>Menu</b></td><td>menu #62</td></tr><tr><td><b>Genre</b></td><td>action</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$1628000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$1620000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Swing** (shown in the menu's name table as "SWING") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 77, and it is number 62 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the title screen shows "SWING" and a smiling blue blob wearing a Santa hat, with "START". Pressing Start shows "STAGE 1", "1P X 3" and "SCORE 000", then a dark green board with crystal blocks, coil springs, grey boulders, blue gems, flames and drifting snowflakes. The player is the blue blob, which the D-pad moves around the board; what A does was not found. The bar at the bottom shows "1P X3" (lives), "TIME" counting down from 80 and "SCORE". In the first test lives were lost after a few seconds of play, each time returning to the "STAGE 1" screen. The board layout is the same as in [Spring World](Spring_World.md).

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$05` | CHR size bits (written to `$201A`) |
| 4-5 | `$1628` | PRG offset ÷ `$1000` → `$1628000` |
| 6-7 | `$0B10` | CHR offset word → `$0B10000` (2bpp) or `$1620000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_077_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_077_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Action games*
