<table align="right"><tr><th colspan="2">Monster Chaser</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_057_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>57</td></tr><tr><td><b>Menu</b></td><td>menu #45</td></tr><tr><td><b>Genre</b></td><td>maze</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$1538000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$12B0000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Monster Chaser** (shown in the menu's name table as "MONSTER CHASER") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 57, and it is number 45 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), this game starts straight away on a grassy board criss-crossed by pale blue paths. The player (marked "1P" at the bottom left, with a lives count "×02") moves a small blue and orange creature along the paths, while a red and black creature marked "COM" also moves through the maze, and a "TIME" counter in the middle counts down. When the time ran out in one test, the player lost a life and the "COM" creature changed colour, so the two sides appear to take turns chasing each other. Small items sometimes appear on the paths.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$04` | CHR size bits (written to `$201A`) |
| 4-5 | `$1538` | PRG offset ÷ `$1000` → `$1538000` |
| 6-7 | `$0958` | CHR offset word → `$0958000` (2bpp) or `$12B0000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_057_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_057_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Maze games*
