<table align="right"><tr><th colspan="2">Curly Monkey2</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_005_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>5</td></tr><tr><td><b>Menu</b></td><td>menu #1</td></tr><tr><td><b>Genre</b></td><td>platform</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$1000000</code> (128 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$1080000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Curly Monkey2** (shown in the menu's name table as "CURLY MONKEY2") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 5, and it is number 1 on the 220-game menu.

## Description
A side-scrolling platformer; a small hero runs across grass ledges and floating blocks. (From the [Furbtendulator](../Furbtendulator.md) screenshots; the game has not been documented in detail yet.)

## Background
Curly Monkey 2 is Nice Code Software's sequel to [Curly Monkey](Curly_Monkey.md), with the same kind of
play and larger, more colourful graphics.[^bg-ce]
Fan databases list it as exclusive to the Gamer V Portable and dreamGEAR's Go Gamer.[^bg-ce][^n2]
It is record 5, the first game record after the five records that point at erased flash.
See [Curly Monkey (series)](../Curly_Monkey_%28series%29.md).

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$02` | PRG size: 128 KiB (written to `$410B`) |
| 2 | `$02` | CHR size bits (written to `$201A`) |
| 4-5 | `$1000` | PRG offset ÷ `$1000` → `$1000000` |
| 6-7 | `$0840` | CHR offset word → `$0840000` (2bpp) or `$1080000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_005_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_005_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Platform games*

[^bg-ce]: [Nice Code Software/8-bit plug & play console games (C-E)](https://bootleggames.fandom.com/wiki/Nice_Code_Software/8-bit_plug_%26_play_console_games_(C-E)), BootlegGames Wiki.
[^n2]: [Curly Monkey 2](https://gamesdb.launchbox-app.com/games/details/438002-curly-monkey-2), LaunchBox Games Database.
