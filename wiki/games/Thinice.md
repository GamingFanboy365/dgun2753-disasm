<table align="right"><tr><th colspan="2">Thinice</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_111_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>111</td></tr><tr><td><b>Menu</b></td><td>menu #94</td></tr><tr><td><b>Genre</b></td><td>action</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$17F0000</code> (16 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$1650000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Thinice** (shown in the menu's name table as "THINICE") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 111, and it is number 94 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the title screen shows a "THINICE" logo on a green background, with "START". After "GET READY", the game shows a dark blue ice field below a striped bank with fir trees. The player is a white rabbit-like character that the D-pad moves across the ice, leaving a pink line behind it; the lines appear to be cuts in the ice, possibly to cut off the creatures. A blue bird, a yellow bear, a pink mushroom and a brown fox wander the field, along with a small orange key-like item. The numbers along the top read "00", "3" and "5"; the middle number fell by one each time the player was lost, so it appears to count lives, and "GET READY" was shown again before each restart.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$05` | PRG size: 16 KiB (written to `$410B`) |
| 2 | `$05` | CHR size bits (written to `$201A`) |
| 4-5 | `$17F0` | PRG offset ÷ `$1000` → `$17F0000` |
| 6-7 | `$0B28` | CHR offset word → `$0B28000` (2bpp) or `$1650000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_111_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_111_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Action games*
