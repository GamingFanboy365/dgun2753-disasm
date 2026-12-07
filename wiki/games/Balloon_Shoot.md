<table align="right"><tr><th colspan="2">Balloon Shoot</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_143_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>143</td></tr><tr><td><b>Menu</b></td><td>menu #106</td></tr><tr><td><b>Genre</b></td><td>shooter</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0C20000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0F36000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Balloon Shoot** (shown in the menu's name table as "BALLOON SHOOT") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 143, and it is number 106 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the title screen is the game's own background (a house, a fence and green mushrooms under a blue sky) with "START" written above a crosshair. Pressing Start begins a timed round in which red balloons with cat-like faces float up the screen. The player moves the crosshair with the D-pad and shoots with A, and each balloon popped adds one to the counter at the bottom right. A timer at the bottom left counts down from 60 seconds, and when it runs out the game returns to the "START" screen. An "EXIT" sign also sits on the fence at the bottom.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$0C20` | PRG offset ÷ `$1000` → `$0C20000` |
| 6-7 | `$0F36` | CHR offset word → `$0F36000` (2bpp) or `$1E6C000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$01` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_143_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_143_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Shooting games*
