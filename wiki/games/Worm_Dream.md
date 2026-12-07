<table align="right"><tr><th colspan="2">Worm Dream</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_084_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>84</td></tr><tr><td><b>Menu</b></td><td>menu #69</td></tr><tr><td><b>Genre</b></td><td>maze</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$16B0000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$16A8000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Worm Dream** (shown in the menu's name table as "WORM DREAM") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 84, and it is number 69 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the title screen shows "WORM DREAM" with a pink worm on a hill beside a small house, and "START". The game is a maze on a green field with walls of orange and blue beads; the player is a pink worm moved with the D-pad, among round brown enemies with yellow rings, orange fruits and a blue cross that turns like a turnstile. The bar at the top shows "1 P ×3" (lives), "TIME" counting down from 999 and "SCORE", and Start pauses the game ("PAUSE"). Touching an enemy appears to cost a life, after which a "STAGE 1" screen shows the lives and score left.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$05` | CHR size bits (written to `$201A`) |
| 4-5 | `$16B0` | PRG offset ÷ `$1000` → `$16B0000` |
| 6-7 | `$0B54` | CHR offset word → `$0B54000` (2bpp) or `$16A8000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_084_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_084_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Maze games*
