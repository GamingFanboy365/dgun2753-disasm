<table align="right"><tr><th colspan="2">Water Pipe</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_210_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>210</td></tr><tr><td><b>Menu</b></td><td>menu #167</td></tr><tr><td><b>Genre</b></td><td>puzzle</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0E48000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0FEE000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Water Pipe** (shown in the menu's name table as "WATER PIPE") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 210, and it is number 167 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the title screen spells out "WATER PIPES" letter by letter. Pressing Start shows a dark green grid with a tap at the top and a bottle in the bottom-left corner. The bar at the top shows "LEVEL 1", "1P ×3", the current pipe piece with an arrow to the next one, "UNDO ×1" and "SCORE". The D-pad moves a square cursor and A lays the current piece (straight pipes, bends and T-joints were seen) in that square. A gauge at the right fills up over time, apparently the water timer, so the goal appears to be to build a pipe from the tap to the bottle before the water flows.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$0E48` | PRG offset ÷ `$1000` → `$0E48000` |
| 6-7 | `$0FEE` | CHR offset word → `$0FEE000` (2bpp) or `$1FDC000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_210_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_210_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Puzzle games*
