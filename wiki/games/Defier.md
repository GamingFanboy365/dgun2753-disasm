<table align="right"><tr><th colspan="2">Defier</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_032_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>32</td></tr><tr><td><b>Menu</b></td><td>menu #20</td></tr><tr><td><b>Genre</b></td><td>puzzle</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$13F8000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$1170000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Defier** (shown in the menu's name table as "DEFIER") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 32, and it is number 20 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the title screen shows a man in a red cap raising a gloved fist, the word "Defier" and "START"; pressing Start begins the game. The player is a small man on a dark walkway at the bottom of the screen, below five green lanes divided by striped rails, in which red round mines, small blue figures and spinning star-shaped blades slide sideways; at the top is a grey strip with machines. Left and Right move the man along the walkway, and at one point he stepped up into the lowest lane, where he was soon hit and the lives counter dropped. The goal appears to be to climb through the lanes to the top while avoiding the moving objects. The bar at the bottom shows "TIME" counting down from about 6:00 and a heart with "×3" (lives); Start pauses the game.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$04` | CHR size bits (written to `$201A`) |
| 4-5 | `$13F8` | PRG offset ÷ `$1000` → `$13F8000` |
| 6-7 | `$08B8` | CHR offset word → `$08B8000` (2bpp) or `$1170000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_032_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_032_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Puzzle games*
