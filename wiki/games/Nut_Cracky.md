<table align="right"><tr><th colspan="2">Nut Cracky</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_187_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>187</td></tr><tr><td><b>Menu</b></td><td>menu #146</td></tr><tr><td><b>Genre</b></td><td>action</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0D90000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0FB2000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Nut Cracky** (shown in the menu's name table as "NUT CRACKY") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 187, and it is number 146 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the title screen reads "NUT CRACKY" between rows of stars, with a nutcracker figure and "PRESS START BUTTON". Start shows "SAVE THE PRINCESS" and then the playing field, a green table seen from above with a princess in the top left corner, holes, grates and a pink disc. The player controls a small black nutcracker soldier that starts at the right side and walks in all four directions; orange and red figures walk around the board. The player lost a life when one of them reached the soldier, after which the screen showed "STAGE 1", "1P×2" and the score. The goal appears to be to reach the princess.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$0D90` | PRG offset ÷ `$1000` → `$0D90000` |
| 6-7 | `$0FB2` | CHR offset word → `$0FB2000` (2bpp) or `$1F64000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$01` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_187_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_187_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Action games*
