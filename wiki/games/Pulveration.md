<table align="right"><tr><th colspan="2">Pulveration</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_193_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>193</td></tr><tr><td><b>Menu</b></td><td>menu #152</td></tr><tr><td><b>Genre</b></td><td>action</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0DC0000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0FC4000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Pulveration** (shown in the menu's name table as "PULVERATION") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 193, and it is number 152 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the title screen reads "PULVERATION" in green, with a block-built letter "P", a yellow dome and "START". The game is seen from above, on a single screen of a town with lakes, buildings, trees and bridges. The player controls a small yellow tank that starts near the bottom middle and moves in all four directions; A appears to fire. Several purple enemy tanks move around the town. No score or lives counter was visible in the tests.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$0DC0` | PRG offset ÷ `$1000` → `$0DC0000` |
| 6-7 | `$0FC4` | CHR offset word → `$0FC4000` (2bpp) or `$1F88000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$01` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_193_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_193_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Action games*
