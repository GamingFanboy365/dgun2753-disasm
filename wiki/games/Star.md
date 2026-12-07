<table align="right"><tr><th colspan="2">Star</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_042_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>42</td></tr><tr><td><b>Menu</b></td><td>menu #30</td></tr><tr><td><b>Genre</b></td><td>platform</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$1480000</code> (16 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$11B0000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Star** (shown in the menu's name table as "STAR") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 42, and it is number 30 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the title screen reads "STAR" and "START" on a black background; pressing Start begins the game. Despite the "platform" label, it plays as a side-scrolling shooter: the player steers a small green winged craft through a purple building with columns, barrels and carved orange blocks along the ceiling and floor. Holding Right or Left scrolls the level in that direction, A fires a short burst of three white shots, and B produced a spread of cyan dots. Small yellow and cyan flying enemies appear along the way. No score, lives or timer were shown on screen during the test.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$05` | PRG size: 16 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$1480` | PRG offset ÷ `$1000` → `$1480000` |
| 6-7 | `$11B0` | CHR offset word → `$11B0000` (2bpp) or `$2360000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_042_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_042_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Platform games*
