<table align="right"><tr><th colspan="2">Poleaxe</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_062_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>62</td></tr><tr><td><b>Menu</b></td><td>menu #50</td></tr><tr><td><b>Genre</b></td><td>shooter</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$1570000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$1738000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Poleaxe** (shown in the menu's name table as "POLEAXE") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 62, and it is number 50 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the title screen shows "POLEAXE" in a striped frame inside a machine, with "START" on a green grid. After Start, a screen reads "PLAYER 1" and "START", and the game begins. It is a sideways-scrolling shoot-'em-up: the player flies a small ship to the right through a mechanical base of pipes, vents and machinery, and A appears to fire. The bar at the bottom shows the remaining ships (3), a green energy bar and the score. The ship was lost quickly in the tests, and the "PLAYER 1" "START" screen came back before each new life.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$05` | CHR size bits (written to `$201A`) |
| 4-5 | `$1570` | PRG offset ÷ `$1000` → `$1570000` |
| 6-7 | `$0B9C` | CHR offset word → `$0B9C000` (2bpp) or `$1738000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_062_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_062_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Shooting games*
