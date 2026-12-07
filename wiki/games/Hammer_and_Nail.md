<table align="right"><tr><th colspan="2">Hammer and Nail</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_170_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>170</td></tr><tr><td><b>Menu</b></td><td>menu #130</td></tr><tr><td><b>Genre</b></td><td>action</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0D08000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0F88000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Hammer and Nail** (shown in the menu's name table as "HAMMER AND NAIL") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 170, and it is number 130 on the 220-game menu.

## Description
A hammer game on a checkerboard; the title shows a hammer and nail. (From the [Furbtendulator](../Furbtendulator.md) screenshots; the game has not been documented in detail yet.)

## Background
The BootlegGames Wiki lists *Hammer and Nail* among the games of [Nice Code Software](../Nice_Code_Software.md).[^bgw] It describes the game as follows:
> Originally produced for (and credited to) Power Joy Ltd. The player controls a hammer and must hit nails when they hover over holes on the playfield. There are two versions of the game with different background music.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$0D08` | PRG offset ÷ `$1000` → `$0D08000` |
| 6-7 | `$0F88` | CHR offset word → `$0F88000` (2bpp) or `$1F10000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_170_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_170_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Action games*

[^bgw]: [Nice Code Software/8-bit plug & play console games (G-L)](https://bootleggames.fandom.com/wiki/Nice_Code_Software/8-bit_plug_%26_play_console_games_(G-L)#Hammer_and_Nail), BootlegGames Wiki (text CC BY-SA 3.0).
