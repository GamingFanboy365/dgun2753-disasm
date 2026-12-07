<table align="right"><tr><th colspan="2">Hexapod War</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_235_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>235</td></tr><tr><td><b>Menu</b></td><td>menu #203</td></tr><tr><td><b>Genre</b></td><td>action</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0EE8000</code> (16 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0F8E000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Hexapod War** (shown in the menu's name table as "HEXAPOD WAR") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 235, and it is number 203 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the title screen shows "HEXAPOD WAR" and a boy holding a net and a box, and pressing Start begins the game. The scene is underwater, with seaweed and dark leaves along the bottom; the player controls a small orange six-legged bug that moves in all directions with the D-pad. Other creatures include a black centipede-like animal, snails, an orange worm, a small blue bug and a blue zigzag shape. Two numbers are shown at the top: 5 at the left and 0 at the right. In about half a minute of moving around and pressing A neither number changed, so the goal could not be worked out; Start pauses the game.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$05` | PRG size: 16 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$0EE8` | PRG offset ÷ `$1000` → `$0EE8000` |
| 6-7 | `$0F8E` | CHR offset word → `$0F8E000` (2bpp) or `$1F1C000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_235_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_235_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Action games*
