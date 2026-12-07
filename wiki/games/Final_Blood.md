<table align="right"><tr><th colspan="2">Final Blood</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_162_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>162</td></tr><tr><td><b>Menu</b></td><td>menu #122</td></tr><tr><td><b>Genre</b></td><td>shooter</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0CC0000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0F68000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Final Blood** (shown in the menu's name table as "FINAL BLOOD") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 162, and it is number 122 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the title screen shows "Final Blood" in orange over jungle hills and a watchtower, with "START", and a demonstration of play runs if it is left alone; in the run that worked, the game began after Start, A and Start had been pressed in turn. A "STAGE 01" screen with "SCORE 00000000" comes first. The view is first-person, with two guns at the bottom aimed at a grass field below a line of trees, where tanks drive along the horizon. The D-pad moves a small orange sight and A fires, with a muzzle flash and explosions on the horizon. The top of the screen shows a soldier's portrait, "SCORE", an "HP" bar and "TIME" (03.5 at the start); the game looks almost the same as [Frontal Fire](Frontal_Fire.md).

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$0CC0` | PRG offset ÷ `$1000` → `$0CC0000` |
| 6-7 | `$0F68` | CHR offset word → `$0F68000` (2bpp) or `$1ED0000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$01` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_162_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_162_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Shooting games*
