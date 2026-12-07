<table align="right"><tr><th colspan="2">Primitive Man</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_121_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>121</td></tr><tr><td><b>Menu</b></td><td>menu #192</td></tr><tr><td><b>Genre</b></td><td>platform</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$07C0000</code> (256 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0780000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Primitive Man** (shown in the menu's name table as "PRIMITIVE MAN") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 121, and it is number 192 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the title screen reads "PRIMITIVE MAN", with a caveman sitting by a fire and roasting meat, and "START". The player controls a caveman with red hair walking to the right along a night-time city street with a fence, bins and pink trees. A jumps, and B makes him swing or throw something. A bar at the bottom shows lives ("03"), a counter for bottles, which went up when he picked one up, and three pieces of meat that appear to be health; the caveman lost a piece of meat and then a life after being hit by enemies such as purple flying creatures. See also [Primitive Woman](Primitive_Woman.md).

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$01` | PRG size: 256 KiB (written to `$410B`) |
| 2 | `$00` | CHR size bits (written to `$201A`) |
| 4-5 | `$07C0` | PRG offset ÷ `$1000` → `$07C0000` |
| 6-7 | `$0780` | CHR offset word → `$0780000` (2bpp) or `$0F00000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$01` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_121_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_121_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Platform games*
