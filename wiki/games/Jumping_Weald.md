<table align="right"><tr><th colspan="2">Jumping Weald</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_050_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>50</td></tr><tr><td><b>Menu</b></td><td>menu #38</td></tr><tr><td><b>Genre</b></td><td>platform</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$14F0000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$12F0000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Jumping Weald** (shown in the menu's name table as "JUMPING WEALD") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 50, and it is number 38 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), after Start the screen shows "STAGE 01" and then a riverside scene with tall green pipes standing in the water. The player controls a small blue creature that starts on top of a pipe; A jumps, and holding Right while jumping carried it to the right. Falling into the water costs a life, and the heart counter at the top left went down from 5 in the tests. Small items such as bells and torches float in the air, and a "BONUS" number counts down next to the score. Later a tally screen showed four kinds of item worth 500, 300, 200 and 100 points each, so the goal appears to be to jump from pipe to pipe and collect them.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$04` | CHR size bits (written to `$201A`) |
| 4-5 | `$14F0` | PRG offset ÷ `$1000` → `$14F0000` |
| 6-7 | `$0978` | CHR offset word → `$0978000` (2bpp) or `$12F0000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_050_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_050_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Platform games*
