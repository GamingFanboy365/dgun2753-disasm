<table align="right"><tr><th colspan="2">Team Star</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_079_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>79</td></tr><tr><td><b>Menu</b></td><td>menu #64</td></tr><tr><td><b>Genre</b></td><td>platform</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$1648000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$1640000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Team Star** (shown in the menu's name table as "TEAM STAR") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 79, and it is number 64 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the title screen shows "TEAM STAR" over a sea with palm-tree islands. Pressing Start shows "STAGE 01", "1P× 3" and "TOTAL SCORE 000000", then a grassy field below a row of pipes. The player is a stack of three smiling red stars that Left and Right move along the ground; pressing A throws the top star up towards the pipes, and it then falls back onto the stack. Purple ball creatures calling "HELP" appear at the pipes, along with a black ball creature and a small red bird. The goal appears to be to reach the purple creatures with the thrown star; the bar at the bottom shows "00/05", which appears to count them, and a score.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$05` | CHR size bits (written to `$201A`) |
| 4-5 | `$1648` | PRG offset ÷ `$1000` → `$1648000` |
| 6-7 | `$0B20` | CHR offset word → `$0B20000` (2bpp) or `$1640000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_079_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_079_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Platform games*
