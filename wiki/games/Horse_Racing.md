<table align="right"><tr><th colspan="2">Horse Racing</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_117_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>117</td></tr><tr><td><b>Menu</b></td><td>menu #215</td></tr><tr><td><b>Genre</b></td><td>sports</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0280000</code> (256 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td>unknown</td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Horse Racing** (shown in the menu's name table as "HORSE RACING") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 117, and it is number 215 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), Horse Racing has no title screen of its own: the game begins at once with a rider galloping to the right on a brown horse across a dirt track, with trees and clouds scrolling behind. Obstacles such as logs and rocks roll in along the ground, and if the horse runs into one the rider is thrown off and lies on the track while the riderless horse runs off. Pressing A made the horse leap; jumping too early still let a log hit it. No score, timer or lives counter was shown on screen in the runs made, so the goal appears to be simply to jump the obstacles and stay in the saddle.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$01` | PRG size: 256 KiB (written to `$410B`) |
| 2 | `$00` | CHR size bits (written to `$201A`) |
| 4-5 | `$0280` | PRG offset ÷ `$1000` → `$0280000` |
| 6-7 | `$0140` | CHR offset word → `$0140000` (2bpp) or `$0280000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$10` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_117_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_117_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Sports games*
