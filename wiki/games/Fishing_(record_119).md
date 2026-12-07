''For the other game named Fishing, see [Fishing (record 12)](Fishing_%28record_12%29.md).''

<table align="right"><tr><th colspan="2">Fishing</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_119_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>119</td></tr><tr><td><b>Menu</b></td><td>menu #190</td></tr><tr><td><b>Genre</b></td><td>sports</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$06C0000</code> (256 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0680000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Fishing** (shown in the menu's name table as "FISHING") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 119, and it is number 190 on the 220-game menu.

## Description
A fishing game with "Freedom" and "King Fish" modes and a pond, lake or gulf. (From the [Furbtendulator](../Furbtendulator.md) screenshots; the game has not been documented in detail yet.)

## Background
The BootlegGames Wiki lists *Fishing* among the games of [Nice Code Software](../Nice_Code_Software.md).[^bgw] It describes the game as follows:
> A fishing game, featuring two unique gameplay modes - Freedom and King Fish. Many advanced options are available, such as changing the location or time of day.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$01` | PRG size: 256 KiB (written to `$410B`) |
| 2 | `$00` | CHR size bits (written to `$201A`) |
| 4-5 | `$06C0` | PRG offset ÷ `$1000` → `$06C0000` |
| 6-7 | `$0680` | CHR offset word → `$0680000` (2bpp) or `$0D00000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_119_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_119_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Sports games*

[^bgw]: [Nice Code Software/8-bit plug & play console games (F)](https://bootleggames.fandom.com/wiki/Nice_Code_Software/8-bit_plug_%26_play_console_games_(F)#Fishing), BootlegGames Wiki (text CC BY-SA 3.0).
