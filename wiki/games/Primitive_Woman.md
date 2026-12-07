<table align="right"><tr><th colspan="2">Primitive Woman</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_122_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>122</td></tr><tr><td><b>Menu</b></td><td>menu #193</td></tr><tr><td><b>Genre</b></td><td>platform</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0840000</code> (256 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0800000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Primitive Woman** (shown in the menu's name table as "PRIMITIVE WOMAN") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 122, and it is number 193 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the title screen reads "PRIMITIVE WOMAN", with a cavewoman standing between two rocks, and "START". The player controls a cavewoman with blue hair in a snowy village with houses and a brick tower. A jumps, letting her climb onto the snowy roofs, and B makes her kick or strike. The bar at the bottom is the same as in [Primitive Man](Primitive_Man.md): lives ("03"), a bottle counter and three pieces of meat that appear to be health.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$01` | PRG size: 256 KiB (written to `$410B`) |
| 2 | `$00` | CHR size bits (written to `$201A`) |
| 4-5 | `$0840` | PRG offset ÷ `$1000` → `$0840000` |
| 6-7 | `$0800` | CHR offset word → `$0800000` (2bpp) or `$1000000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$01` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_122_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_122_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Platform games*
