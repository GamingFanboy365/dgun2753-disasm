<table align="right"><tr><th colspan="2">Egg Contest</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_157_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>157</td></tr><tr><td><b>Menu</b></td><td>menu #118</td></tr><tr><td><b>Genre</b></td><td>platform</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0C90000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0F5E000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Egg Contest** (shown in the menu's name table as "EGG CONTEST") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 157, and it is number 118 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the title screen is a film strip showing a hen and a wooden "EGG CONTEST" sign, with "PRESS START BUTTON" below. Pressing Start shows "STAGE 01", "1P×3", an egg-bag icon with "×08", and "SCORE 0000000". In the stage a hen walks along a rail at the top and drops eggs, which fall through several floating platforms; the player controls an orange fox-like animal on the ground, which Left and Right move. The goal appears to be to catch the falling eggs, since one that reached the ground broke. A counter at the top left read "00/30" and later "00/27", and three hearts at the top right appear to be lives; Start pauses the game.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$0C90` | PRG offset ÷ `$1000` → `$0C90000` |
| 6-7 | `$0F5E` | CHR offset word → `$0F5E000` (2bpp) or `$1EBC000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_157_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_157_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Platform games*
