<table align="right"><tr><th colspan="2">Brother Ball</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_145_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>145</td></tr><tr><td><b>Menu</b></td><td>menu #107</td></tr><tr><td><b>Genre</b></td><td>action</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0C30000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0E90000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Brother Ball** (shown in the menu's name table as "BROTHER BALL") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 145, and it is number 107 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the game opens with a large white letter on a black screen (an "R" in one screenshot), followed by a title screen reading "BROTHER B LL" with an egg-shaped character in place of the "A". After Start, the player controls a group of three egg-shaped brothers on a stage under four hanging pipes. Left and Right move the group, and A or B changes how they stand: stacked in a tower, as a triangle, or side by side. Eggs appear at the mouths of the pipes, some saying "HELP", and a small green bird flies around. The bottom bar shows a counter reading "00/05" and a score, and the goal appears to be rescuing five of the eggs, though no rescue happened in the test runs.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$05` | CHR size bits (written to `$201A`) |
| 4-5 | `$0C30` | PRG offset ÷ `$1000` → `$0C30000` |
| 6-7 | `$0E90` | CHR offset word → `$0E90000` (2bpp) or `$1D20000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$01` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_145_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_145_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Action games*
