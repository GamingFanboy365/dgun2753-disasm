<table align="right"><tr><th colspan="2">Toy Factory</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_206_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>206</td></tr><tr><td><b>Menu</b></td><td>menu #163</td></tr><tr><td><b>Genre</b></td><td>action</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0E28000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0FE4000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Toy Factory** (shown in the menu's name table as "TOY FACTORY") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 206, and it is number 163 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the title screen shows "TOY FACTORY" and "START" above four coloured bins. Pressing Start shows "STAGE 01", "1P×3" and "SCORE 000000", then the factory: objects such as alarm clocks, black bombs and a red ball drop from a red funnel onto conveyor belts and then fall towards a row of four bins (red, green, pink with recycling arrows, and blue) hanging on a chain at the bottom. Left and Right shift the row of bins along the chain, and a green frog-like figure sits in a glass tube on the left. The goal appears to be to move the right bin under each falling object. The bar at the top shows green icons (apparently lives), "TIME" counting down from 0555 and "SCORE"; in the first test a life was lost after about 15 seconds.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$0E28` | PRG offset ÷ `$1000` → `$0E28000` |
| 6-7 | `$0FE4` | CHR offset word → `$0FE4000` (2bpp) or `$1FC8000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$01` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_206_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_206_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Action games*
