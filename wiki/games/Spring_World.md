<table align="right"><tr><th colspan="2">Spring World</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_202_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>202</td></tr><tr><td><b>Menu</b></td><td>menu #160</td></tr><tr><td><b>Genre</b></td><td>puzzle</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0E08000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0FDA000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Spring World** (shown in the menu's name table as "SPRING WORLD") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 202, and it is number 160 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the title screen shows a "NATURE CLAN" plaque above the words "SPRING WORLD", framed by coloured blocks. Pressing Start shows "STAGE 1", "1P × 3" and "SCORE 000", then an orange board laid out with glassy blocks, hatched coil springs and wandering creatures (purple spinning shapes, brown beetles and sparkles). The player is a small red round character that the D-pad moves around the board; what A does was not found. The bar at the bottom shows "1P ×3" (lives), a "TIME" counting down from 80 and "SCORE". In the first test two lives were lost within about half a minute, each time returning to the "STAGE 1" screen, so touching the creatures appears to be fatal. The board layout is the same as in [Swing](Swing.md).

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$0E08` | PRG offset ÷ `$1000` → `$0E08000` |
| 6-7 | `$0FDA` | CHR offset word → `$0FDA000` (2bpp) or `$1FB4000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_202_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_202_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Puzzle games*
