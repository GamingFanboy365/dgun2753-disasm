<table align="right"><tr><th colspan="2">Harbor</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_095_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>95</td></tr><tr><td><b>Menu</b></td><td>menu #79</td></tr><tr><td><b>Genre</b></td><td>shooter</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$1788000</code> (16 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$1700000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Harbor** (shown in the menu's name table as "HARBOR") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 95, and it is number 79 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the title screen shows "HARBOR" in green letters over a picture of a propeller fighter plane, with "START" below. The game is set in a harbour at night, with a burning battleship and a quay at the bottom of the screen. The player moves a green square sight around the screen with the D-pad and presses A to fire at enemy planes, some of which dive toward the harbour. Two numbers are shown at the top: the left one went from 10 to 09 during play and appears to count enemy planes, and the right one went from 3 down to 0, when "GAME OVER" appeared, so it appears to be lives.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$05` | PRG size: 16 KiB (written to `$410B`) |
| 2 | `$05` | CHR size bits (written to `$201A`) |
| 4-5 | `$1788` | PRG offset ÷ `$1000` → `$1788000` |
| 6-7 | `$0B80` | CHR offset word → `$0B80000` (2bpp) or `$1700000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_095_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_095_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Shooting games*
