<table align="right"><tr><th colspan="2">Caribbean</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_087_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>87</td></tr><tr><td><b>Menu</b></td><td>menu #71</td></tr><tr><td><b>Genre</b></td><td>casino</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$1764000</code> (16 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$1110000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Caribbean** (shown in the menu's name table as "CARIBBEAN") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 87, and it is number 71 on the 220-game menu.

## Description
Caribbean stud poker. (From the [Furbtendulator](../Furbtendulator.md) screenshots; the game has not been documented in detail yet.)

## Background
The BootlegGames Wiki lists *Caribbean Poker* in the *Other casino games* section of its page on [Nice Code Software](../Nice_Code_Software.md)'s casino and casual games.[^bgw]
It describes this version as follows:
> Not known to be included on any Techno Source or Excalibur systems, and only known to exist as a VT32 conversion (which was likely VT03-based originally). The game's HUD more closely resembles the Excalibur titles, so it may originate from a scrapped game concept for the World Series of Poker systems.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$05` | PRG size: 16 KiB (written to `$410B`) |
| 2 | `$00` | CHR size bits (written to `$201A`) |
| 4-5 | `$1764` | PRG offset ÷ `$1000` → `$1764000` |
| 6-7 | `$0888` | CHR offset word → `$0888000` (2bpp) or `$1110000` (4bpp) |
| 8-9 | `$24` `$44` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_087_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_087_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Casino games*

[^bgw]: [Nice Code Software/Casino and casual games](https://bootleggames.fandom.com/wiki/Nice_Code_Software/Casino_and_casual_games#Caribbean_Poker), BootlegGames Wiki (text CC BY-SA 3.0).
