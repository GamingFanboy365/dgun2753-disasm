<table align="right"><tr><th colspan="2">Undersea Arena</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_247_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>247</td></tr><tr><td><b>Menu</b></td><td>menu #210</td></tr><tr><td><b>Genre</b></td><td>puzzle</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0F24000</code> (16 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0FE6000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Undersea Arena** (shown in the menu's name table as "UNDERSEA ARENA") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 247, and it is number 210 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the title screen reads "UNDERSEA ARENA" and "PRESS START BUTTON". Pressing Start shows "STAGE 1", then a large blue grid framed by dark rock, with a panel below showing "BOMB 20", a grid reference such as "B-31", a flag marked "1P", and a table of four rows of circles in groups of five, four, three and two. A red cursor moves over the grid with the D-pad, and pressing A drops a bomb on that square: the screen cuts to a porthole view of an underwater explosion with "1P -10", and the square is then marked on the grid. The goal appears to be to find hidden targets, possibly submarines of the sizes shown in the table, in the style of Battleship.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$05` | PRG size: 16 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$0F24` | PRG offset ÷ `$1000` → `$0F24000` |
| 6-7 | `$0FE6` | CHR offset word → `$0FE6000` (2bpp) or `$1FCC000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_247_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_247_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Puzzle games*
