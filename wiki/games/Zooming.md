<table align="right"><tr><th colspan="2">Zooming</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_017_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>17</td></tr><tr><td><b>Menu</b></td><td>menu #218</td></tr><tr><td><b>Genre</b></td><td>shooter</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$1330000</code> (64 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$16B8000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Zooming** (shown in the menu's name table as "ZOOMING") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 17, and it is number 218 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the title screen shows "Zooming" above a red and blue fighter jet in front of the Earth, with "START". In the tests, pressing Start or A on the title did not reliably begin a game. Every so often a screen with "STAGE 1" and "SCORE 00000" appeared, with a red ship at the bottom between rows of metal girders, three hearts and a ship with "×3" in the corner, but the title screen came back soon afterwards without any input, so this appears to be a demo. How to start the game itself was not found.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$03` | PRG size: 64 KiB (written to `$410B`) |
| 2 | `$05` | CHR size bits (written to `$201A`) |
| 4-5 | `$1330` | PRG offset ÷ `$1000` → `$1330000` |
| 6-7 | `$0B5C` | CHR offset word → `$0B5C000` (2bpp) or `$16B8000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_017_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_017_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Shooting games*
