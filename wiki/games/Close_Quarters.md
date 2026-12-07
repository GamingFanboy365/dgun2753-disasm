<table align="right"><tr><th colspan="2">Close Quarters</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_220_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>220</td></tr><tr><td><b>Menu</b></td><td>menu #177</td></tr><tr><td><b>Genre</b></td><td></td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0EA0000</code> (16 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0F48000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Close Quarters** (shown in the menu's name table as "CLOSE QUARTERS") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 220, and it is number 177 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the title screen reads "CLOSE QUARTERS" with "START" below. After Start, the game shows a 3-D view over a green checkered plain with hills on the horizon. Jets fly in from all sides, and the player moves a green crosshair with the D-pad and fires with A. A number at the top left starts at 10 and went down to 09 after a jet was shot, so it appears to count the enemies left. The number at the top right starts at 3 and goes down as the player is hit, so it appears to be the lives. When it reaches 0, "GAME OVER" appears.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$05` | PRG size: 16 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$0EA0` | PRG offset ÷ `$1000` → `$0EA0000` |
| 6-7 | `$0F48` | CHR offset word → `$0F48000` (2bpp) or `$1E90000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$01` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_220_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_220_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games*
