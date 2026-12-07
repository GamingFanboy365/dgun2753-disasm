<table align="right"><tr><th colspan="2">Tactful</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_224_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>224</td></tr><tr><td><b>Menu</b></td><td>menu #181</td></tr><tr><td><b>Genre</b></td><td>maze</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0EB8000</code> (16 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0F58000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Tactful** (shown in the menu's name table as "TACTFUL") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 224, and it is number 181 on the 220-game menu.

## Description
A maze game with tanks; the title shows a soldier. (From the [Furbtendulator](../Furbtendulator.md) screenshots; the game has not been documented in detail yet.)

## Background
The BootlegGames Wiki lists *Tactful* as a version of *Jungly Guy*, one of the games of [Nice Code Software](../Nice_Code_Software.md).[^bgw] It describes the original game and this version as follows:
> The player controls a Native American man, and must capture ducks in bags that are laid out on the playfield. The player character must face backwards to place each bag, rather than facing forwards towards the enemy; only one bag can be laid at a time.

*Tactful*:
> A variant from the unknown Firecore-affiliated game set. Graphics are altered to be military-themed, with the player dropping grenades.

*This entry was matched by name. Whether this record is exactly the version described has not been checked.*

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$05` | PRG size: 16 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$0EB8` | PRG offset ÷ `$1000` → `$0EB8000` |
| 6-7 | `$0F58` | CHR offset word → `$0F58000` (2bpp) or `$1EB0000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$01` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_224_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_224_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Maze games*

[^bgw]: [Nice Code Software/8-bit plug & play console games (G-L)](https://bootleggames.fandom.com/wiki/Nice_Code_Software/8-bit_plug_%26_play_console_games_(G-L)#Tactful), BootlegGames Wiki (text CC BY-SA 3.0).
