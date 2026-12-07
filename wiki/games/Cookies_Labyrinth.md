<table align="right"><tr><th colspan="2">Cookies Labyrinth</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_151_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>151</td></tr><tr><td><b>Menu</b></td><td>menu #113</td></tr><tr><td><b>Genre</b></td><td>maze</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0C60000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0F4E000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Cookies Labyrinth** (shown in the menu's name table as "COOKIES LABYRINTH") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 151, and it is number 113 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the title screen reads "COOKIES LABYRINTH" in coloured letters inside a maze-like border, with "START" below. After Start, the player guides a small red animal through a maze with the D-pad, picking up round cookies scattered around it. A gift box in the middle of the maze has a counter under it that goes up by one for each cookie, and each cookie adds 5 to the score. The bar at the top shows "TIME" (counting down from 60), "LEVEL 1" and "SCORE". Start pauses the game ("PAUSE").

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$0C60` | PRG offset ÷ `$1000` → `$0C60000` |
| 6-7 | `$0F4E` | CHR offset word → `$0F4E000` (2bpp) or `$1E9C000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_151_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_151_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Maze games*
