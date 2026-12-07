<table align="right"><tr><th colspan="2">Highway Rider</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_128_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>128</td></tr><tr><td><b>Menu</b></td><td>menu #196</td></tr><tr><td><b>Genre</b></td><td>racing</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0A40000</code> (128 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0E60000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Highway Rider** (shown in the menu's name table as "HIGHWAY RIDER") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 128, and it is number 196 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the title screen shows a motorcyclist and the "HIGHWAY RIDER" logo, and pressing Start shows "STAGE 1" with "TIME", "1P 00:00" and "COM 00:00". The race is split-screen: the player's yellow motorcycle on the top road and a computer rider ("COM") on the bottom road, each with a speed in km/h and a race clock between them. After a traffic light, holding A makes the player's bike accelerate; when A was not held, the player's bike stayed at the start line while the computer rider rode away. The roadside is a snowy town with trees, benches and "GO" signs. The layout is the same as [Extreme Rally](Extreme_Rally.md).

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$02` | PRG size: 128 KiB (written to `$410B`) |
| 2 | `$04` | CHR size bits (written to `$201A`) |
| 4-5 | `$0A40` | PRG offset ÷ `$1000` → `$0A40000` |
| 6-7 | `$0E60` | CHR offset word → `$0E60000` (2bpp) or `$1CC0000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_128_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_128_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Racing games*
