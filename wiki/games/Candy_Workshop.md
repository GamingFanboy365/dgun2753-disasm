<table align="right"><tr><th colspan="2">Candy Workshop</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_148_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>148</td></tr><tr><td><b>Menu</b></td><td>menu #110</td></tr><tr><td><b>Genre</b></td><td>action</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0C48000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0F42000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Candy Workshop** (shown in the menu's name table as "CANDY WORKSHOP") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 148, and it is number 110 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the title screen reads "CANDY WORKSHOP" above a bear holding a gift box, with "START" below, and it alternates with a demo. Pressing Start while the title is showing leads to a "STAGE 01" screen. The player's bear moves freely around a dark room with the D-pad. Candies such as lollipops come out of five coloured chutes on the right and travel toward a green column on the left. A counter at the top left counted down from 20 while the score stayed at zero; in the demo, the score went up to 20 when the bear was next to the column. A panel at the bottom shows four kinds of candy, and the goal appears to be catching candies, but this was not confirmed.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$0C48` | PRG offset ÷ `$1000` → `$0C48000` |
| 6-7 | `$0F42` | CHR offset word → `$0F42000` (2bpp) or `$1E84000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_148_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_148_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Action games*
