<table align="right"><tr><th colspan="2">Coast Guard</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_221_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>221</td></tr><tr><td><b>Menu</b></td><td>menu #178</td></tr><tr><td><b>Genre</b></td><td>shooter</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0EA4000</code> (16 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0F4A000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Coast Guard** (shown in the menu's name table as "COAST GUARD") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 221, and it is number 178 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the title screen reads "COASTGUARD" over a purple plane with a star on it, against an orange sky. After Start, a screen shows "STAGE 1", "1P×3" and "SCORE 000000". The player's red plane flies left and right along the horizon above a sea with tropical islands, and A and B appear to drop bombs on the boats sailing below. Hitting a boat gave 100 points. "TIME" at the top counts down from 1000, with the lives (3) and "SCORE" below it, and Start pauses the game ("paused").

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$05` | PRG size: 16 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$0EA4` | PRG offset ÷ `$1000` → `$0EA4000` |
| 6-7 | `$0F4A` | CHR offset word → `$0F4A000` (2bpp) or `$1E94000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_221_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_221_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Shooting games*
