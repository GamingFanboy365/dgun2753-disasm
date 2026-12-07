<table align="right"><tr><th colspan="2">Distinction</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_034_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>34</td></tr><tr><td><b>Menu</b></td><td>menu #22</td></tr><tr><td><b>Genre</b></td><td>shooter</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$1410000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$1408000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Distinction** (shown in the menu's name table as "DISTINCTION") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 34, and it is number 22 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the title screen shows "DISTINCTION" inside a magnifying glass over a starfield, with "START"; if left alone it runs a demonstration of play. It is a spot-the-difference game, not a shooter: two almost identical pictures (a house, a traffic light, a red ball, trees and a train) are shown side by side, with "SPOT×5" at the top. The D-pad moves a magic-wand cursor over the left picture while a ring follows the same spot on the right one, and A appears to choose a spot. Pressing B marked one difference with a ring and lowered both "SPOT" and the "HITS" count at the bottom right without scoring, so "HITS" appears to count hints. The bottom panel also shows "SCORE" and a shrinking bar that appears to be a timer; the game is the same as [Difference](Difference.md) with other pictures.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$05` | CHR size bits (written to `$201A`) |
| 4-5 | `$1410` | PRG offset ÷ `$1000` → `$1410000` |
| 6-7 | `$0A04` | CHR offset word → `$0A04000` (2bpp) or `$1408000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_034_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_034_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Shooting games*
