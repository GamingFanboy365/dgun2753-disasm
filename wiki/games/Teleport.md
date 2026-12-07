<table align="right"><tr><th colspan="2">Teleport</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_110_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>110</td></tr><tr><td><b>Menu</b></td><td>menu #93</td></tr><tr><td><b>Genre</b></td><td>puzzle</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$17EC000</code> (16 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$17E8000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Teleport** (shown in the menu's name table as "TELEPORT") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 110, and it is number 93 on the 220-game menu.

## Description
A maze puzzle with teleporters. (From the [Furbtendulator](../Furbtendulator.md) screenshots; the game has not been documented in detail yet.)

## Background
The BootlegGames Wiki lists *Teleport (VT03)* as a version of *Gate*, one of the games of [Nice Code Software](../Nice_Code_Software.md).[^bgw] It describes the original game and this version as follows:
> The player controls a small mushroom-like character, who must collect hearts placed around a maze. However, the maze is filled with doors that teleport the mushroom around; as most areas are barricaded off, the player has to use the doors to access the majority of hearts.

*Teleport (VT03)*:
> A VT03 conversion; while named after the *Teleport* version, the graphics are modeled after the 8-bit version of *Trans-Mission* (though are redrawn in comparison). Appears to have originally featured a "Copyright 2004" legal notice.

*This entry was matched by name. Whether this record is exactly the version described has not been checked.*

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$05` | PRG size: 16 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$17EC` | PRG offset ÷ `$1000` → `$17EC000` |
| 6-7 | `$0BF4` | CHR offset word → `$0BF4000` (2bpp) or `$17E8000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_110_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_110_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Puzzle games*

[^bgw]: [Nice Code Software/8-bit plug & play console games (G-L)](https://bootleggames.fandom.com/wiki/Nice_Code_Software/8-bit_plug_%26_play_console_games_(G-L)#Teleport_(VT03)), BootlegGames Wiki (text CC BY-SA 3.0).
