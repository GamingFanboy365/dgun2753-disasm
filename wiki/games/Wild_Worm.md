<table align="right"><tr><th colspan="2">Wild Worm</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_211_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>211</td></tr><tr><td><b>Menu</b></td><td>menu #168</td></tr><tr><td><b>Genre</b></td><td>action</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0E50000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0FF0000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Wild Worm** (shown in the menu's name table as "WILD WORM") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 211, and it is number 168 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the title screen shows "WILD WORM" by a tree with a face, with a worm on the grass and "START". Pressing Start shows "STAGE 1", "1P X 5" and "TOTAL SCORE 0000", then a meadow with tufts of grass below the tree. The player is a green worm that the D-pad moves around the meadow, where apples and cherries appear along with an ant, a bee and other small creatures. The corner shows the worm with "X5" (lives) and the score; a life was lost in the test, returning to the "STAGE 1" screen. One description of the game says the worm goes around the level eating food, and that the food disappears once the worm is full.[^n1]

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$0E50` | PRG offset ÷ `$1000` → `$0E50000` |
| 6-7 | `$0FF0` | CHR offset word → `$0FF0000` (2bpp) or `$1FE0000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_211_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_211_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Action games*

[^n1]: [Wild Worm](https://gamesdb.launchbox-app.com/games/details/416096-wild-worm), LaunchBox Games Database.
