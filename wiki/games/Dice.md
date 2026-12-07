<table align="right"><tr><th colspan="2">Dice</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_201_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>201</td></tr><tr><td><b>Menu</b></td><td>menu #159</td></tr><tr><td><b>Genre</b></td><td>puzzle</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0FF8000</code> (16 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0FD8000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Dice** (shown in the menu's name table as "DICE") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 201, and it is number 159 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the title screen shows the word "DiCe" in blue bubble letters and "START"; pressing Start begins the game. The board is an isometric checkerboard of green and magenta squares, with a brown panel at the top left showing four diagonal arrows. The D-pad rolls a white die one square diagonally at a time, and its faces turn as it rolls; one face has a red star, and a second die with a red star on top stands in the middle of the board. "SCORE" (00000) and "TIME" (counting down from 70) are shown at the bottom. Rolling the die up to and beside the starred die did not change the score in these tests, so the goal could not be worked out.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$05` | PRG size: 16 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$0FF8` | PRG offset ÷ `$1000` → `$0FF8000` |
| 6-7 | `$0FD8` | CHR offset word → `$0FD8000` (2bpp) or `$1FB0000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_201_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_201_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Puzzle games*
