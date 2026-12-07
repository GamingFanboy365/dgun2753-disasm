<table align="right"><tr><th colspan="2">Enchanter 2</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_213_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>213</td></tr><tr><td><b>Menu</b></td><td>menu #170</td></tr><tr><td><b>Genre</b></td><td>platform</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0E80000</code> (16 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0F2E000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Enchanter 2** (shown in the menu's name table as "ENCHANTER 2") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 213, and it is number 170 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the title screen reads only "ENCHANTER", above a hooded figure holding a green orb and the word "START". Pressing Start shows "STAGE 1", "1P×3" and "SCORE 00000", then a temple room with two pillars and three frames topped by gargoyles, which appear to be portals. The player is a hooded wizard who walks along the floor with Left and Right; A fires a small white spark upward and B jumps. Green spider-like creatures come out of the frames, and fireballs and blue drops fall from above. The bar at the bottom shows the lives ("×3") and the score; compare [Enchanter](Enchanter.md).

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$05` | PRG size: 16 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$0E80` | PRG offset ÷ `$1000` → `$0E80000` |
| 6-7 | `$0F2E` | CHR offset word → `$0F2E000` (2bpp) or `$1E5C000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_213_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_213_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Platform games*
