<table align="right"><tr><th colspan="2">Mad Xmas</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_053_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>53</td></tr><tr><td><b>Menu</b></td><td>menu #41</td></tr><tr><td><b>Genre</b></td><td>action</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$1508000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$1718000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Mad Xmas** (shown in the menu's name table as "MAD XMAS") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 53, and it is number 41 on the 220-game menu.

## Description
A Christmas game: Santa throws presents from a cloud over a snowy forest. (From the [Furbtendulator](../Furbtendulator.md) screenshots; the game has not been documented in detail yet.)

## Background
The BootlegGames Wiki lists *Mad Xmas (VT03)* as a version of *Mad Xmas*, one of the games of [Nice Code Software](../Nice_Code_Software.md).[^bgw] It describes the original game and this version as follows:
> A game similar to *Kaboom!* for the Atari 2600 (though it is not connected to the other Activision clone games). An evil Santa Claus throws "presents" down at an elf, and the elf must collect the good presents and avoid bad ones (such as bombs), which will blow him up into a skeleton.

*Mad Xmas (VT03)*:
> A VT03 conversion that uses graphics similar to the original 8-bit version (with added colors/shading), but changes the player to a blue bear, similar to the *Care Bear* hack.

*This entry was matched by name. Whether this record is exactly the version described has not been checked.*

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$05` | CHR size bits (written to `$201A`) |
| 4-5 | `$1508` | PRG offset ÷ `$1000` → `$1508000` |
| 6-7 | `$0B8C` | CHR offset word → `$0B8C000` (2bpp) or `$1718000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_053_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_053_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Action games*

[^bgw]: [Nice Code Software/8-bit plug & play console games (M-O)](https://bootleggames.fandom.com/wiki/Nice_Code_Software/8-bit_plug_%26_play_console_games_(M-O)#Mad_Xmas_(VT03)), BootlegGames Wiki (text CC BY-SA 3.0).
