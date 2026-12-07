<table align="right"><tr><th colspan="2">Man in Red</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_054_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>54</td></tr><tr><td><b>Menu</b></td><td>menu #42</td></tr><tr><td><b>Genre</b></td><td>action</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$1510000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$1728000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Man in Red** (shown in the menu's name table as "MAN IN RED") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 54, and it is number 42 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the title screen reads "MAN IN RED" over a man in red clothes seen from behind, with "START" below; Start shows "LEVEL 1". The player controls the man in red, who runs left and right along the grass at the bottom of the screen with a gun. Birds fly across the sky, and A fires a shot straight up; hitting a bird added 100 points to the score at the top right. The bar at the top also shows the lives ("x 3").

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$05` | CHR size bits (written to `$201A`) |
| 4-5 | `$1510` | PRG offset ÷ `$1000` → `$1510000` |
| 6-7 | `$0B94` | CHR offset word → `$0B94000` (2bpp) or `$1728000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_054_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_054_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Action games*
