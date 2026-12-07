<table align="right"><tr><th colspan="2">Mike Pig</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_056_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>56</td></tr><tr><td><b>Menu</b></td><td>menu #44</td></tr><tr><td><b>Genre</b></td><td>maze</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$1530000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$1528000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Mike Pig** (shown in the menu's name table as "MIKE PIG") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 56, and it is number 44 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the title screen reads "Mike Pig" beside a cartoon pig standing on grass, with "START" below. The game is a maze: the player moves a small character through a maze of purple bead walls on a blue background, and wedges of cheese are placed around it, with a cheese counter ("000") in a box in the middle. The bar at the top shows "TIME", which counts down, "LEVEL 1" and "SCORE". The goal appears to be to collect all the cheese before the time runs out.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$05` | CHR size bits (written to `$201A`) |
| 4-5 | `$1530` | PRG offset ÷ `$1000` → `$1530000` |
| 6-7 | `$0A94` | CHR offset word → `$0A94000` (2bpp) or `$1528000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_056_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_056_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Maze games*
