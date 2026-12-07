<table align="right"><tr><th colspan="2">Guard Radish</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_115_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>115</td></tr><tr><td><b>Menu</b></td><td>menu #86</td></tr><tr><td><b>Genre</b></td><td>action</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0100000</code> (512 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td>unknown</td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Guard Radish** (shown in the menu's name table as "GUARD RADISH") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 115, and it is number 86 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the title screen shows "GUARD RADISH" with a frightened carrot-like radish and flying saucers; Start shows a "Help!!!" picture of the radish, and A then starts "LEVEL 1". The radish sits on a seat at the end of a dirt path that comes from a hole, and six small red flags next to the path appear to mark places to build defences. The D-pad moves a silver glove cursor between the flags, but pressing A or B there did not visibly build anything in these tests. Red furry creatures come out of the hole and walk down the path, and each one that reached the radish lowered the heart counter (from 5 to 3). The top bar shows two small icons, the hearts and "SCORE" (10 at the start); the game appears to be a tower-defence game.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$00` | PRG size: 512 KiB (written to `$410B`) |
| 2 | `$00` | CHR size bits (written to `$201A`) |
| 4-5 | `$0100` | PRG offset ÷ `$1000` → `$0100000` |
| 6-7 | `$0080` | CHR offset word → `$0080000` (2bpp) or `$0100000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$10` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_115_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_115_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Action games*
