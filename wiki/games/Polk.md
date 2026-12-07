<table align="right"><tr><th colspan="2">Polk</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_192_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>192</td></tr><tr><td><b>Menu</b></td><td>menu #151</td></tr><tr><td><b>Genre</b></td><td>action</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0DB8000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0FC2000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Polk** (shown in the menu's name table as "POLK") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 192, and it is number 151 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the title screen reads "POLK" over a picture of a person at a machine, with "START"; the next screen reads "SELECT OR PLAYERS: 1". The game is pinball on a single table with bumpers, targets, two lanes at the top and two flippers at the bottom. Holding Down and letting go launched the ball from the lane on the right. A number at the top left shows the balls left (it went from 5 to 4 when a ball drained), and hitting targets raised the score in the box at the bottom left (to 150 and then 250); a second score box is at the bottom right, possibly for a second player.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$0DB8` | PRG offset ÷ `$1000` → `$0DB8000` |
| 6-7 | `$0FC2` | CHR offset word → `$0FC2000` (2bpp) or `$1F84000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$01` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_192_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_192_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Action games*
