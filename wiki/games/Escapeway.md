<table align="right"><tr><th colspan="2">Escapeway</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_158_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>158</td></tr><tr><td><b>Menu</b></td><td>menu #119</td></tr><tr><td><b>Genre</b></td><td>platform</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0C98000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0F60000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Escapeway** (shown in the menu's name table as "ESCAPEWAY") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 158, and it is number 119 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the title screen shows "NATURE CLAN" above the "ESCAPEWAY" logo and "START", and a demonstration of play runs before it. The player is a stack of three red balls with faces, one of them wearing sunglasses, rather than a red-haired hero. Right moves the stack forward through a side-scrolling landscape of hills and pillars, A jumps (for example onto a pillar), and Up and Down appeared to change the order of the three balls. Enemies include a walking black bomb and small blue carts. The top left shows a three-ball icon with "× 3" (lives), and a number at the top right counts down from about 100, apparently a timer.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$0C98` | PRG offset ÷ `$1000` → `$0C98000` |
| 6-7 | `$0F60` | CHR offset word → `$0F60000` (2bpp) or `$1EC0000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_158_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_158_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Platform games*
