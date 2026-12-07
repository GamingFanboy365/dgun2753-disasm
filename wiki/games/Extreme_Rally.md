<table align="right"><tr><th colspan="2">Extreme Rally</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_126_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>126</td></tr><tr><td><b>Menu</b></td><td>menu #194</td></tr><tr><td><b>Genre</b></td><td>racing</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0A00000</code> (128 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0CA0000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Extreme Rally** (shown in the menu's name table as "EXTREME RALLY") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 126, and it is number 194 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the title screen shows the "EXTREME RALLY" logo and a rally car, and pressing Start shows a "SECTION 1" screen with "RESULT" and "TOTAL" times for "1P" and "2P". The race is split-screen, with player 1's view on top and player 2's below, each with a yellow car and a green car on a road and a traffic light at the start. Holding A accelerates (the "1P" speed in km/h rose to 189) and Up and Down move the car across the road; without a second player the other car drove off by itself. The road has hazards such as a stretch of purple water with a ramp, and "GO ON!" signs; a "TIME" counter at the top counts up. [Highway Rider](Highway_Rider.md) has the same layout with motorcycles.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$02` | PRG size: 128 KiB (written to `$410B`) |
| 2 | `$04` | CHR size bits (written to `$201A`) |
| 4-5 | `$0A00` | PRG offset ÷ `$1000` → `$0A00000` |
| 6-7 | `$0CA0` | CHR offset word → `$0CA0000` (2bpp) or `$1940000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$01` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_126_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_126_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Racing games*
