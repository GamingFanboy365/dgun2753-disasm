<table align="right"><tr><th colspan="2">Super Hero</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_124_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>124</td></tr><tr><td><b>Menu</b></td><td>menu #10</td></tr><tr><td><b>Genre</b></td><td>platform</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0940000</code> (256 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0900000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Super Hero** (shown in the menu's name table as "SUPER HERO") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 124, and it is number 10 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the title screen shows "Super Hero" above a grinning man in red giving a thumbs-up among coloured stars, with "START". The game is a side-scrolling platformer on green girders over grey machinery: the player starts in a small pink car, Right moves forward and A jumps. Touching the floating stars raises the star counter, and arrow signs, floating platforms and small dark crouching enemies line the way. The bar at the bottom shows the star count, "TIME" counting down from about 290, and a face with "×05" (lives); after a life was lost the hero reappeared on foot. The screen layout and counters are the same as in [The Hacker](The_Hacker.md).

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$01` | PRG size: 256 KiB (written to `$410B`) |
| 2 | `$00` | CHR size bits (written to `$201A`) |
| 4-5 | `$0940` | PRG offset ÷ `$1000` → `$0940000` |
| 6-7 | `$0900` | CHR offset word → `$0900000` (2bpp) or `$1200000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$01` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_124_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_124_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Platform games*
