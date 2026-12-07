<table align="right"><tr><th colspan="2">King</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_013_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>13</td></tr><tr><td><b>Menu</b></td><td>menu #220</td></tr><tr><td><b>Genre</b></td><td>platform</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$11D0000</code> (64 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$11C0000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**King** (shown in the menu's name table as "KING") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 13, and it is number 220 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the title screen shows a roaring gorilla above a gold frame reading "KING", and Start begins "STAGE 1". The player controls a small blue gorilla walking right through a jungle with stone blocks overhead and three hearts at the top right. A jumps; there are gaps in the ground, and the gorilla fell into them several times when walking right. Further on, ropes or vines hang down from stone blocks and a striped creature sits on a raised block, so the stage appears to involve climbing as well as jumping.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$03` | PRG size: 64 KiB (written to `$410B`) |
| 2 | `$04` | CHR size bits (written to `$201A`) |
| 4-5 | `$11D0` | PRG offset ÷ `$1000` → `$11D0000` |
| 6-7 | `$08E0` | CHR offset word → `$08E0000` (2bpp) or `$11C0000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_013_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_013_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Platform games*
