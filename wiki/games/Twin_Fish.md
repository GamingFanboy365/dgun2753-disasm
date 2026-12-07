<table align="right"><tr><th colspan="2">Twin Fish</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_114_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>114</td></tr><tr><td><b>Menu</b></td><td>menu #97</td></tr><tr><td><b>Genre</b></td><td>puzzle</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$1800000</code> (16 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$1670000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Twin Fish** (shown in the menu's name table as "TWIN FISH") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 114, and it is number 97 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the title screen shows "TWIN FISH" above a yellow fish looking at its reflection in a mirror on the sea floor, with "START". Pressing Start shows twelve windows in three rows, each briefly showing a purple, green or orange fish before they all go dark. The D-pad moves a pointing hand, and pressing A with the hand over a window shows the fish behind it, so the goal appears to be to find matching pairs from memory. Along the bottom is a bar with an hourglass, a shell and a green fish that swims back and forth, which appears to be a timer.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$05` | PRG size: 16 KiB (written to `$410B`) |
| 2 | `$05` | CHR size bits (written to `$201A`) |
| 4-5 | `$1800` | PRG offset ÷ `$1000` → `$1800000` |
| 6-7 | `$0B38` | CHR offset word → `$0B38000` (2bpp) or `$1670000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_114_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_114_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Puzzle games*
