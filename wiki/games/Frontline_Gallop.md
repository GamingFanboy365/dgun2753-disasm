<table align="right"><tr><th colspan="2">Frontline Gallop</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_127_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>127</td></tr><tr><td><b>Menu</b></td><td>menu #195</td></tr><tr><td><b>Genre</b></td><td>shooter</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0A20000</code> (128 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0B80000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Frontline Gallop** (shown in the menu's name table as "FRONTLINE GALLOP") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 127, and it is number 195 on the 220-game menu.

## Description
An overhead jeep game with a map briefing by an officer. (From the [Furbtendulator](../Furbtendulator.md) screenshots; the game has not been documented in detail yet.)

## Background
The BootlegGames Wiki lists *Frontline Gallop* among the games of [Nice Code Software](../Nice_Code_Software.md).[^bgw] It describes the game as follows:
> Originally produced for (and credited to) Power Joy Ltd. A scrolling, top-down war game where the player controls a tank armed with soldiers, and must shoot enemy tanks and bases while also strategically releasing soldiers so they can attack.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$02` | PRG size: 128 KiB (written to `$410B`) |
| 2 | `$01` | CHR size bits (written to `$201A`) |
| 4-5 | `$0A20` | PRG offset ÷ `$1000` → `$0A20000` |
| 6-7 | `$0B80` | CHR offset word → `$0B80000` (2bpp) or `$1700000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$01` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_127_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_127_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Shooting games*

[^bgw]: [Nice Code Software/8-bit plug & play console games (F)](https://bootleggames.fandom.com/wiki/Nice_Code_Software/8-bit_plug_%26_play_console_games_(F)#Frontline_Gallop), BootlegGames Wiki (text CC BY-SA 3.0).
