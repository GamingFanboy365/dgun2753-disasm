<table align="right"><tr><th colspan="2">Toad in the Hole</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_205_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>205</td></tr><tr><td><b>Menu</b></td><td>menu #162</td></tr><tr><td><b>Genre</b></td><td>action</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0E20000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0FE2000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Toad in the Hole** (shown in the menu's name table as "TOAD IN THE HOLE") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 205, and it is number 162 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), no title screen was seen: the game starts straight away on a field with nine holes in three rows, under a bar showing a countdown timer (00:36 a few seconds in), "STAGE 01" and a hit counter. Purple and pink creatures and green plants pop out of the holes; the D-pad moves a wooden mallet between the holes and A brings it down, and hitting a purple creature raised the counter from 00 to 01. When the timer reaches 00:00, a "SCORE" screen lists the plant at -200, the purple creature at 100 and the pink creature at 300 points each, with a "TOTAL". The goal is therefore to hit the creatures and leave the plants alone.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$0E20` | PRG offset ÷ `$1000` → `$0E20000` |
| 6-7 | `$0FE2` | CHR offset word → `$0FE2000` (2bpp) or `$1FC4000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$01` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_205_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_205_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Action games*
