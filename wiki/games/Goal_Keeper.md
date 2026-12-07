<table align="right"><tr><th colspan="2">Goal Keeper</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_232_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>232</td></tr><tr><td><b>Menu</b></td><td>menu #189</td></tr><tr><td><b>Genre</b></td><td>sports</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0EDC000</code> (16 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0F7E000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Goal Keeper** (shown in the menu's name table as "GOAL KEEPER") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 232, and it is number 189 on the 220-game menu.

## Description
A football (soccer) goalkeeping game. (From the [Furbtendulator](../Furbtendulator.md) screenshots; the game has not been documented in detail yet.)

## Background
The BootlegGames Wiki lists *Goal Keeper* among the games of [Nice Code Software](../Nice_Code_Software.md).[^bgw] It describes the game as follows:
> A game where the player controls Elmo from the *Sesame Street* series, and must attempt to block the incoming soccer balls from landing inside of the net. The balls are shot at a very high speed, making the game rather difficult to play.

*This entry was matched by name. Whether this record is exactly the version described has not been checked.*

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$05` | PRG size: 16 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$0EDC` | PRG offset ÷ `$1000` → `$0EDC000` |
| 6-7 | `$0F7E` | CHR offset word → `$0F7E000` (2bpp) or `$1EFC000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_232_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_232_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Sports games*

[^bgw]: [Nice Code Software/8-bit plug & play console games (G-L)](https://bootleggames.fandom.com/wiki/Nice_Code_Software/8-bit_plug_%26_play_console_games_(G-L)#Goal_Keeper), BootlegGames Wiki (text CC BY-SA 3.0).
