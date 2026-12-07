<table align="right"><tr><th colspan="2">Seamaid</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_197_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>197</td></tr><tr><td><b>Menu</b></td><td>menu #155</td></tr><tr><td><b>Genre</b></td><td>platform</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0DE0000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0FCC000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Seamaid** (shown in the menu's name table as "SEAMAID") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 197, and it is number 155 on the 220-game menu.

## Description
A platform game under water; the title reads "Sea-Maid". (From the [Furbtendulator](../Furbtendulator.md) screenshots; the game has not been documented in detail yet.)

## Background
The BootlegGames Wiki lists *Sea-Maid* among the games of [Nice Code Software](../Nice_Code_Software.md).[^bgw] It describes the game as follows:
> Clone of "Melody's Daring Dive" from the PC game *The Little Mermaid II: Return to the Sea*; the graphics are closely modeled after the original. The player must dive for gems under the ocean.

*This entry was matched by name. Whether this record is exactly the version described has not been checked.*

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$0DE0` | PRG offset ÷ `$1000` → `$0DE0000` |
| 6-7 | `$0FCC` | CHR offset word → `$0FCC000` (2bpp) or `$1F98000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$01` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_197_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_197_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Platform games*

[^bgw]: [Nice Code Software/8-bit plug & play console games (Q-S)](https://bootleggames.fandom.com/wiki/Nice_Code_Software/8-bit_plug_%26_play_console_games_(Q-S)#Sea-Maid), BootlegGames Wiki (text CC BY-SA 3.0).
