<table align="right"><tr><th colspan="2">Cannonade</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_219_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>219</td></tr><tr><td><b>Menu</b></td><td>menu #176</td></tr><tr><td><b>Genre</b></td><td>shooter</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0E9C000</code> (16 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0F44000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Cannonade** (shown in the menu's name table as "CANNONADE") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 219, and it is number 176 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the title screen reads "CANNONADE" on a starfield with a planet, with "START" below. After Start, the player controls a blue cannon on a rail at the bottom of the screen and moves it left and right. A fires shots straight up at pink and red alien ships that fly around above. Each hit gave 10 points to the score at the top, and icons at the top left show the lives left. It is a fixed-screen shooter rather than a side-scrolling one, and Start pauses the game ("PAUSE").

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$05` | PRG size: 16 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$0E9C` | PRG offset ÷ `$1000` → `$0E9C000` |
| 6-7 | `$0F44` | CHR offset word → `$0F44000` (2bpp) or `$1E88000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$01` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_219_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_219_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Shooting games*
