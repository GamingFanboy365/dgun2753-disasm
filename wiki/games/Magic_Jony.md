<table align="right"><tr><th colspan="2">Magic Jony</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_137_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>137</td></tr><tr><td><b>Menu</b></td><td>menu #100</td></tr><tr><td><b>Genre</b></td><td>platform</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0BC0000</code> (64 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0EFC000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Magic Jony** (shown in the menu's name table as "MAGIC JONY") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 137, and it is number 100 on the 220-game menu.

## Description
A platform game with ladders; the title shows a cat. (From the [Furbtendulator](../Furbtendulator.md) screenshots; the game has not been documented in detail yet.)

## Background
The BootlegGames Wiki lists *Magic Jony* among the games of [Nice Code Software](../Nice_Code_Software.md).[^bgw] It describes the game as follows:
> Originally produced for (and credited to) Power Joy Ltd. A platforming game starring the titular Jony, who has set out to defeat the monsters that have invaded the "green land" and turned it into a wasteland by using his magic plant. The goal of each level is to eat a certain amount of monsters with the flower, then eat the next set of enemies to find a certain amount of keys and beat the boss.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$03` | PRG size: 64 KiB (written to `$410B`) |
| 2 | `$05` | CHR size bits (written to `$201A`) |
| 4-5 | `$0BC0` | PRG offset ÷ `$1000` → `$0BC0000` |
| 6-7 | `$0EFC` | CHR offset word → `$0EFC000` (2bpp) or `$1DF8000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_137_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_137_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Platform games*

[^bgw]: [Nice Code Software/8-bit plug & play console games (M-O)](https://bootleggames.fandom.com/wiki/Nice_Code_Software/8-bit_plug_%26_play_console_games_(M-O)#Magic_Jony), BootlegGames Wiki (text CC BY-SA 3.0).
