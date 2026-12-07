<table align="right"><tr><th colspan="2">IQ Champion</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_236_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>236</td></tr><tr><td><b>Menu</b></td><td>menu #184</td></tr><tr><td><b>Genre</b></td><td>action</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0EEC000</code> (16 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0F94000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**IQ Champion** (shown in the menu's name table as "IQ CHAMPION") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 236, and it is number 184 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the title screen shows a cartoon boy jumping beside a smiling sun, with a bee flying past, the words "presents to start", the title "IQ CHAMPION" and "LEVEL 1". Pressing A started the game. The player controls a small boy who walks left and right along the grass at the bottom of the screen; A fires a shot straight up. Small birds or insects fly about near the top of the screen, and shooting one added 100 points to the five-digit score at the bottom right. Two pumpkin icons at the bottom left appear to be lives, and orange heart outlines appeared in the sky as the round went on.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$05` | PRG size: 16 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$0EEC` | PRG offset ÷ `$1000` → `$0EEC000` |
| 6-7 | `$0F94` | CHR offset word → `$0F94000` (2bpp) or `$1F28000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_236_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_236_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Action games*
