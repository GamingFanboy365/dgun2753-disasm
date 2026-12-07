<table align="right"><tr><th colspan="2">Wonder Rabbit</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_134_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>134</td></tr><tr><td><b>Menu</b></td><td>menu #201</td></tr><tr><td><b>Genre</b></td><td>platform</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0B60000</code> (128 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0B40000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Wonder Rabbit** (shown in the menu's name table as "WONDER RABBIT") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 134, and it is number 201 on the 220-game menu.

## Description
A side-scrolling platformer; the title shows a kangaroo-like rabbit. (From the [Furbtendulator](../Furbtendulator.md) screenshots; the game has not been documented in detail yet.)

## Background
The BootlegGames Wiki lists *Wonder Rabbit (Power Joy)* as a version of *Pikachu ("Pikachu5")*, one of the games of [Nice Code Software](../Nice_Code_Software.md).[^bgw] It describes the original game and this version as follows:
> *Pikachu* is a *Pokémon*-themed platforming-adventure game. The player controls five characters, each of which have different abilities: Pikachu can shoot, Nuzleaf can climb, Combusken can fly, Marshtomp can swim, and Hariyama can punch.

*Wonder Rabbit (Power Joy)*:
> Changes the players to five rabbits; some of the background graphics are also altered. Only features levels 1 and 2; likely released as a "pair" with *Diveman*.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$02` | PRG size: 128 KiB (written to `$410B`) |
| 2 | `$01` | CHR size bits (written to `$201A`) |
| 4-5 | `$0B60` | PRG offset ÷ `$1000` → `$0B60000` |
| 6-7 | `$0B40` | CHR offset word → `$0B40000` (2bpp) or `$1680000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_134_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_134_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Platform games*

[^bgw]: [Nice Code Software/8-bit plug & play console games (P)](https://bootleggames.fandom.com/wiki/Nice_Code_Software/8-bit_plug_%26_play_console_games_(P)#Wonder_Rabbit_(Power_Joy)), BootlegGames Wiki (text CC BY-SA 3.0).
