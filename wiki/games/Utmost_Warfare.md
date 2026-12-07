<table align="right"><tr><th colspan="2">Utmost Warfare</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_207_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>207</td></tr><tr><td><b>Menu</b></td><td>menu #164</td></tr><tr><td><b>Genre</b></td><td>shooter</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0E30000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0FE8000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Utmost Warfare** (shown in the menu's name table as "UTMOST WARFARE") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 207, and it is number 164 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the title screen reads "UTMOST WARFARE" beside a small planet on a starfield. Pressing Start shows "1P×5", "SCORE 000000" and "GO TO THE V STAR" under a floating island and a planet. The game is a vertical shooter: the player flies a blue and white fighter over a starfield with a large orange planet, against orange domed saucers, teal bat-shaped craft and blue robots. The corner shows "1P×" with the lives left and the score; in the test three lives were lost within about 20 seconds, for a score of 30.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$0E30` | PRG offset ÷ `$1000` → `$0E30000` |
| 6-7 | `$0FE8` | CHR offset word → `$0FE8000` (2bpp) or `$1FD0000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_207_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_207_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Shooting games*
