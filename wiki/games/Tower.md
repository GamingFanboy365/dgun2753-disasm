<table align="right"><tr><th colspan="2">Tower</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_080_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>80</td></tr><tr><td><b>Menu</b></td><td>menu #65</td></tr><tr><td><b>Genre</b></td><td>platform</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$1660000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$1658000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Tower** (shown in the menu's name table as "TOWER") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 80, and it is number 65 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), a short demo plays first, then the title screen shows "TOWER" over a picture of a girl in a tower window, with "START". Pressing Start shows "STAGE 01", "1P × 03" and "SCORE 000000". The player is a boy with green hair who climbs ladders up the side of a tall brick tower: holding Up makes him climb and the tower scrolls down. A girl waits in one of the windows, a red sign reads "01", and hot-air balloons, a small airship and a cloud with a face fly past. The corner shows the boy's face with "×3" (lives) and three hearts; the goal appears to be to climb to the top of the tower.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$05` | CHR size bits (written to `$201A`) |
| 4-5 | `$1660` | PRG offset ÷ `$1000` → `$1660000` |
| 6-7 | `$0B2C` | CHR offset word → `$0B2C000` (2bpp) or `$1658000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_080_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_080_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Platform games*
