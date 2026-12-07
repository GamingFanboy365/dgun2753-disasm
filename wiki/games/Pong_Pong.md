<table align="right"><tr><th colspan="2">Pong Pong</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_063_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>63</td></tr><tr><td><b>Menu</b></td><td>menu #51</td></tr><tr><td><b>Genre</b></td><td>action</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$1580000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$1578000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Pong Pong** (shown in the menu's name table as "PONG PONG") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 63, and it is number 51 on the 220-game menu.

## Description
An overhead arena game with bouncing balls; the title shows two colliding cars. (From the [Furbtendulator](../Furbtendulator.md) screenshots; the game has not been documented in detail yet.)

## Background
The BootlegGames Wiki lists *PongPong (VT03)* as a version of *PongPong*, one of the games of [Nice Code Software](../Nice_Code_Software.md).[^bgw] It describes the original game and this version as follows:
> Originally produced for (and credited to) Power Joy Ltd. The player controls a red vehicle, and must collide with other vehicles to push them into holes on the playfield. The player can move in eight locked directions, controlled via clockwise and counter-clockwise rotation.

*PongPong (VT03)*:
> A VT03 conversion; the graphics are completely redrawn in comparison to other versions. The player and enemy vehicles are changed to cars on a grass field; the border is changed to beach balls.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$05` | CHR size bits (written to `$201A`) |
| 4-5 | `$1580` | PRG offset ÷ `$1000` → `$1580000` |
| 6-7 | `$0ABC` | CHR offset word → `$0ABC000` (2bpp) or `$1578000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_063_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_063_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Action games*

[^bgw]: [Nice Code Software/8-bit plug & play console games (P)](https://bootleggames.fandom.com/wiki/Nice_Code_Software/8-bit_plug_%26_play_console_games_(P)#PongPong_(VT03)), BootlegGames Wiki (text CC BY-SA 3.0).
