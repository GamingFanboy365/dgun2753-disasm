<table align="right"><tr><th colspan="2">Dejectile</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_155_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>155</td></tr><tr><td><b>Menu</b></td><td>menu #116</td></tr><tr><td><b>Genre</b></td><td>action</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0C80000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0F56000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Dejectile** (shown in the menu's name table as "DEJECTILE") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 155, and it is number 116 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the title screen shows "DEJECTILE", with a small soldier next to "START", and pressing Start shows "STAGE 1" with pictures of the enemies. The game is an overhead maze in the style of *Bomberman*: the player is a green-helmeted soldier among blocks with smiling green faces and round blue tiles, with red propeller robots, a pink capsule and a small green tank as enemies. The D-pad moves the soldier and B dropped a black bomb; soon after it went off the soldier disappeared, apparently caught in the blast, and the stage started again. A timer at the top counts down from 4:00 (it showed 6:00 before play began).

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$0C80` | PRG offset ÷ `$1000` → `$0C80000` |
| 6-7 | `$0F56` | CHR offset word → `$0F56000` (2bpp) or `$1EAC000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_155_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_155_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Action games*
