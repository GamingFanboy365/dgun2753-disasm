<table align="right"><tr><th colspan="2">Fishing Challenge</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_136_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>136</td></tr><tr><td><b>Menu</b></td><td>menu #99</td></tr><tr><td><b>Genre</b></td><td>sports</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0BB0000</code> (64 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0CC8000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Fishing Challenge** (shown in the menu's name table as "FISHING CHALLENGE") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 136, and it is number 99 on the 220-game menu.

## Description
A fishing game ("Fishing Tournament 2003") under the sea. (From the [Furbtendulator](../Furbtendulator.md) screenshots; the game has not been documented in detail yet.)

## Background
The BootlegGames Wiki lists *Fishing Challenge* as a version of *Atlantic Fishing Tournament 2005*, one of the games of [Nice Code Software](../Nice_Code_Software.md).[^bgw] It describes the original game and this version as follows:
> Originally produced for (and credited to) Power Joy Ltd. A fishing game, with a more serious approach compared to *Antiquarium*. The player fishes against a CPU opponent; also features a two-player simultaneous mode.

*Fishing Challenge*:
> Originally produced for (and credited to) Power Joy Ltd. This variant features unique graphics and music tracks, which alternate depending on the selected starting position. It is possible that this version actually predates *Atlantic Fishing Tournament 2005*, but this cannot be determined.

*This entry was matched by name. Whether this record is exactly the version described has not been checked.*

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$03` | PRG size: 64 KiB (written to `$410B`) |
| 2 | `$04` | CHR size bits (written to `$201A`) |
| 4-5 | `$0BB0` | PRG offset ÷ `$1000` → `$0BB0000` |
| 6-7 | `$0CC8` | CHR offset word → `$0CC8000` (2bpp) or `$1990000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$01` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_136_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_136_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Sports games*

[^bgw]: [Nice Code Software/8-bit plug & play console games (0-A)](https://bootleggames.fandom.com/wiki/Nice_Code_Software/8-bit_plug_%26_play_console_games_(0-A)#Fishing_Challenge), BootlegGames Wiki (text CC BY-SA 3.0).
