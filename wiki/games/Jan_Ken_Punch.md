<table align="right"><tr><th colspan="2">Jan Ken Punch</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_116_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>116</td></tr><tr><td><b>Menu</b></td><td>menu #3</td></tr><tr><td><b>Genre</b></td><td>action</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0600000</code> (512 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td>unknown</td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Jan Ken Punch** (shown in the menu's name table as "JAN KEN PUNCH") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 116, and it is number 3 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), this game starts straight away with a red hand on the left and a blue hand on the right, each showing rock, paper or scissors, above three boxes labelled "RED WINS", "DRAW" and "BLUE WINS". Each box shows the button for it: Left for red, A for a draw and Right for blue. The player has to judge the throw: when both hands showed rock, pressing A put a green tick on the screen with "FAST +1". A millisecond timer counts up in the corner, and waiting too long brings up "INSTANT FAIL", "Time out You spend too much time to answer the question" and a "RETRY" button.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$00` | PRG size: 512 KiB (written to `$410B`) |
| 2 | `$00` | CHR size bits (written to `$201A`) |
| 4-5 | `$0600` | PRG offset ÷ `$1000` → `$0600000` |
| 6-7 | `$0300` | CHR offset word → `$0300000` (2bpp) or `$0600000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$10` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_116_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_116_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Action games*
