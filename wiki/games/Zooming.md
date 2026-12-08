<table align="right"><tr><th colspan="2">Zooming</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_017_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>17</td></tr><tr><td><b>Menu</b></td><td>menu #218</td></tr><tr><td><b>Genre</b></td><td>action</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$1330000</code> (64 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$16B8000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Zooming** (shown in the menu's name table as "ZOOMING") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 17, and it is number 218 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the title screen shows "Zooming" above a red and blue fighter jet in front of the Earth, with "START". Left alone, the title switches now and then to a short demo of the first stage. Tapping Start a few times on the title begins the game; in the tests, holding Start down did not. A screen with "STAGE 1" and "SCORE 00000" comes first, with the player's red ship at the bottom between rows of metal girders, and then the screen scrolls up through a space station of teal walkways, girders and pipes. The ship flies in all four directions with the D-pad. Pressing or holding A or B fired nothing in the tests and changed nothing in the game's memory, so how (or whether) the ship shoots was not found. Purple pods fixed to the walls fire orange shots, and blue orbs and other small craft move about. Three hearts and a ship with "×3" are shown at the lower right.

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
*Categories: Games, Action games*
