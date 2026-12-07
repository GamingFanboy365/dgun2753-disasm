<table align="right"><tr><th colspan="2">Bug Catcher</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_146_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>146</td></tr><tr><td><b>Menu</b></td><td>menu #108</td></tr><tr><td><b>Genre</b></td><td>action</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0C38000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0F3A000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Bug Catcher** (shown in the menu's name table as "BUG CATCHER") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 146, and it is number 108 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the title screen shows "BUG CATCHER" with a frog-like creature in a frame of leaves, and "START" below. After Start, a screen shows "STAGE 1", "1P ×3" and "TOTAL SCORE 000000", and the game takes place in a forest at night under a crescent moon. The player is a yellow creature that walks left and right along the ground while small coloured worms come down from the trees, and catching them adds points (the score reached 600 in the test run). One description of the game says the creature must collect worms of the same colour as itself to fill its life meter.[^n1] The bottom panel shows the lives (×3), a row of dots that appears to be that meter, and the "SCORE".

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$0C38` | PRG offset ÷ `$1000` → `$0C38000` |
| 6-7 | `$0F3A` | CHR offset word → `$0F3A000` (2bpp) or `$1E74000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_146_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_146_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Action games*

[^n1]: [Bug Catcher](https://gamesdb.launchbox-app.com/games/details/76372-bug-catcher), LaunchBox Games Database.
