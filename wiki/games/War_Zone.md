<table align="right"><tr><th colspan="2">War Zone</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_209_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>209</td></tr><tr><td><b>Menu</b></td><td>menu #166</td></tr><tr><td><b>Genre</b></td><td>maze</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0E40000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0FEC000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**War Zone** (shown in the menu's name table as "WAR ZONE") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 209, and it is number 166 on the 220-game menu.

## Description
An overhead game in a maze; the title shows a soldier. (From the [Furbtendulator](../Furbtendulator.md) screenshots; the game has not been documented in detail yet.)

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$0E40` | PRG offset ÷ `$1000` → `$0E40000` |
| 6-7 | `$0FEC` | CHR offset word → `$0FEC000` (2bpp) or `$1FD8000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_209_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_209_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Maze games*
