<table align="right"><tr><th colspan="2">Animal Contest</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_142_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>142</td></tr><tr><td><b>Menu</b></td><td>menu #105</td></tr><tr><td><b>Genre</b></td><td>action</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0C18000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0F2C000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Animal Contest** (shown in the menu's name table as "ANIMAL CONTEST") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 142, and it is number 105 on the 220-game menu.

## Description
A two-player game against the computer on a field with holes ("animals" counters). (From the [Furbtendulator](../Furbtendulator.md) screenshots; the game has not been documented in detail yet.)

## Background
The BootlegGames Wiki lists *Animal Contest* among the games of [Nice Code Software](../Nice_Code_Software.md).[^bgw] It describes the game as follows:
> Originally produced for (and credited to) Power Joy Ltd. In the game, two animals are hidden behind a curtain, and the player bets on which one weighs the most. This game's secret credits screen is erroneously blanked out, leading to a blank screen when the button code is entered; though the credits text still exists in the data.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$0C18` | PRG offset ÷ `$1000` → `$0C18000` |
| 6-7 | `$0F2C` | CHR offset word → `$0F2C000` (2bpp) or `$1E58000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_142_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_142_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Action games*

[^bgw]: [Nice Code Software/8-bit plug & play console games (0-A)](https://bootleggames.fandom.com/wiki/Nice_Code_Software/8-bit_plug_%26_play_console_games_(0-A)#Animal_Contest), BootlegGames Wiki (text CC BY-SA 3.0).
