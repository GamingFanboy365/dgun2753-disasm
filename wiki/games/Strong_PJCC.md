<table align="right"><tr><th colspan="2">Strong PJCC</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_204_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>204</td></tr><tr><td><b>Menu</b></td><td>menu #191</td></tr><tr><td><b>Genre</b></td><td>maze</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0E18000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0FE0000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Strong PJCC** (shown in the menu's name table as "STRONG PJCC") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 204, and it is number 191 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the title screen reads "STRONG PILL" (the game is listed in the menu as Strong PJCC), with "PUSH START BUTTON" and two options, "START" and "STRONG PILL", picked with a pill-shaped cursor. Pressing Start leads to a "STAGE 1" screen that stays until Start is pressed again; pressing the D-pad on this screen changed the stage number, so it appears to work as a stage select. The stage is a framed green board filled with rows of light-blue pots and orange pumpkin-like creatures, with a red sparkling object near the middle. The player is a small green creature with red feet that starts in the bottom-left corner and is moved with the D-pad. No score, lives or timer were shown, and the goal could not be worked out from the test.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$0E18` | PRG offset ÷ `$1000` → `$0E18000` |
| 6-7 | `$0FE0` | CHR offset word → `$0FE0000` (2bpp) or `$1FC0000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_204_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_204_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Maze games*
