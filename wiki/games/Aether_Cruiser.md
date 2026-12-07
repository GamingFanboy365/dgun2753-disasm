<table align="right"><tr><th colspan="2">Aether Cruiser</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_139_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>139</td></tr><tr><td><b>Menu</b></td><td>menu #102</td></tr><tr><td><b>Genre</b></td><td>shooter</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0C00000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0F28000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Aether Cruiser** (shown in the menu's name table as "AETHER CRUISER") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 139, and it is number 102 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the title screen shows "AETHER CRUISER" with a spaceship crossing a beam of light and the word "START", and it plays a demo if left alone. Pressing Start shows "STAGE 1", "1P × 3" and "TOTAL SCORE 0", then the game begins. It is not a side-scrolling game: the player's blue ship sits at the bottom of a starfield, moves left and right, and fires upward with A at asteroids and small enemy craft. Shooting an asteroid gave 320 points. The pink panel at the bottom shows the lives left, a green energy bar that shrinks when the ship is hit, the score, a small radar screen, and an "ENEMY" counter.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$0C00` | PRG offset ÷ `$1000` → `$0C00000` |
| 6-7 | `$0F28` | CHR offset word → `$0F28000` (2bpp) or `$1E50000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$01` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_139_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_139_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Shooting games*
