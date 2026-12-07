<table align="right"><tr><th colspan="2">Frontal Fire</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_038_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>38</td></tr><tr><td><b>Menu</b></td><td>menu #26</td></tr><tr><td><b>Genre</b></td><td>shooter</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$1450000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$1448000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Frontal Fire** (shown in the menu's name table as "FRONTAL FIRE") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 38, and it is number 26 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), this game has no separate title screen: after launching it shows a demonstration of play, and pressing Start shows "STAGE 01", "1P×3" and "SCORE 00000000". The view is first-person, with two gun barrels at the bottom of the screen aimed at a grass field with trees and hills behind it, where military trucks drive along the horizon. A small orange dot appears to be the aiming point, and A fires (a muzzle flash appears). The top of the screen shows a soldier's portrait, "SCORE", an "HP" bar and "TIME" (03.5 at the start). [Final Blood](Final_Blood.md) looks almost the same, and Start pauses the game.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$05` | CHR size bits (written to `$201A`) |
| 4-5 | `$1450` | PRG offset ÷ `$1000` → `$1450000` |
| 6-7 | `$0A24` | CHR offset word → `$0A24000` (2bpp) or `$1448000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_038_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_038_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Shooting games*
