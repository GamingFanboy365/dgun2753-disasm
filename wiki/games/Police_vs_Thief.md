<table align="right"><tr><th colspan="2">Police vs Thief</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_191_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>191</td></tr><tr><td><b>Menu</b></td><td>menu #150</td></tr><tr><td><b>Genre</b></td><td>maze</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0DB0000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0FC0000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Police vs Thief** (shown in the menu's name table as "POLICE VS THIEF") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 191, and it is number 150 on the 220-game menu.

## Description
A two-player chase through a road maze: police against a thief. (From the [Furbtendulator](../Furbtendulator.md) screenshots; the game has not been documented in detail yet.)

## Background
The BootlegGames Wiki lists *Police vs Thief (title hack)* as a version of *Police vs Thief - Violent Chasing*, one of the games of [Nice Code Software](../Nice_Code_Software.md).[^bgw] It describes the original game and this version as follows:
> Originally produced for Power Joy Ltd (though the title screen features no direct credit). A game where the player controls a police car and has to catch the thief by running their car into the thief's car.

*Police vs Thief (title hack)*:
> Basic title screen variant that removes the "Violent Chasing" portion of the title. Created as part of a bulk-retitling of games featuring "violent" (or otherwise less child-friendly) words, likely developed for the European market.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$0DB0` | PRG offset ÷ `$1000` → `$0DB0000` |
| 6-7 | `$0FC0` | CHR offset word → `$0FC0000` (2bpp) or `$1F80000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$01` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_191_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_191_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Maze games*

[^bgw]: [Nice Code Software/8-bit plug & play console games (P)](https://bootleggames.fandom.com/wiki/Nice_Code_Software/8-bit_plug_%26_play_console_games_(P)#Police_vs_Thief_(title_hack)), BootlegGames Wiki (text CC BY-SA 3.0).
