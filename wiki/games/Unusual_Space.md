<table align="right"><tr><th colspan="2">Unusual Space</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_082_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>82</td></tr><tr><td><b>Menu</b></td><td>menu #67</td></tr><tr><td><b>Genre</b></td><td>action</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$1690000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$1688000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Unusual Space** (shown in the menu's name table as "UNUSUAL SPACE") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 82, and it is number 67 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the game begins with "STAGE 1" inside a tunnel of green girders drawn in 3-D, with a red armoured figure (the player) at the near end and a blue robot at the far end. Both move around the edges of the tunnel and fire green energy balls at each other. The bar at the bottom shows a red energy bar for "1P" and a blue one for "COM" with "VS" between them, apparently showing each side's energy. The goal appears to be to empty the computer's energy bar before losing your own; Start pauses the game ("PAUSED").

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$05` | CHR size bits (written to `$201A`) |
| 4-5 | `$1690` | PRG offset ÷ `$1000` → `$1690000` |
| 6-7 | `$0B44` | CHR offset word → `$0B44000` (2bpp) or `$1688000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_082_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_082_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Action games*
