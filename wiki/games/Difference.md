<table align="right"><tr><th colspan="2">Difference</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_156_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>156</td></tr><tr><td><b>Menu</b></td><td>menu #117</td></tr><tr><td><b>Genre</b></td><td>puzzle</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0C88000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0EC4000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Difference** (shown in the menu's name table as "DIFFERENCE") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 156, and it is number 117 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the title screen shows "DIFFERENCE" over a starfield with "START"; pressing Start on the title screen shows "STAGE 01" and "TOTAL SCORE 0000000". The game shows two almost identical pictures side by side, such as a castle or a city at night, and "SPOT×5" at the top is the number of differences to find. The D-pad moves a magic-wand cursor over the left picture while a ring follows the same spot on the right one, and A appears to choose a spot. Pressing B made a ring appear on one difference and lowered both the "SPOT" count and the "HITS" count at the bottom right by one without adding points, so "HITS" appears to count hints. The bottom panel also shows "SCORE" and a coloured bar that shrinks over time. [Distinction](Distinction.md) is the same game with other pictures.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$05` | CHR size bits (written to `$201A`) |
| 4-5 | `$0C88` | PRG offset ÷ `$1000` → `$0C88000` |
| 6-7 | `$0EC4` | CHR offset word → `$0EC4000` (2bpp) or `$1D88000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$01` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_156_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_156_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Puzzle games*
