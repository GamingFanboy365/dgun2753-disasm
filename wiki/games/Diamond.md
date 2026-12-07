<table align="right"><tr><th colspan="2">Diamond</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_226_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>226</td></tr><tr><td><b>Menu</b></td><td>menu #183</td></tr><tr><td><b>Genre</b></td><td>action</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0EC0000</code> (16 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0F5C000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Diamond** (shown in the menu's name table as "DIAMOND") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 226, and it is number 183 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the title screen shows "1UP 00" and "HIGH SCORE 50000" above the "DIAMOND" logo and "START". Pressing Start goes straight to a brick-breaking game: a paddle at the bottom of a tall playfield, five rows of coloured bricks, and a gold diamond above the bricks. Left and Right move the paddle and A launches the ball; each brick hit was worth 10 points, and after the first hits the ball was seen resting on the paddle again. The panel at the right shows "HIGH SCORE" (05000 in-game), the "1UP" score, three paddle icons that appear to be spare lives, and "STAGE 1". The goal appears to be to clear the bricks, possibly to reach the diamond.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$05` | PRG size: 16 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$0EC0` | PRG offset ÷ `$1000` → `$0EC0000` |
| 6-7 | `$0F5C` | CHR offset word → `$0F5C000` (2bpp) or `$1EB8000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_226_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_226_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Action games*
