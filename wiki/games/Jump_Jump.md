<table align="right"><tr><th colspan="2">Jump Jump</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_177_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>177</td></tr><tr><td><b>Menu</b></td><td>menu #136</td></tr><tr><td><b>Genre</b></td><td>platform</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0D40000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0F9A000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Jump Jump** (shown in the menu's name table as "JUMP JUMP") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 177, and it is number 136 on the 220-game menu.

## Description
A two-player vertical jumping game up a waterfall. (From the [Furbtendulator](../Furbtendulator.md) screenshots; the game has not been documented in detail yet.)

## Background
The BootlegGames Wiki lists *Jump-Jump* among the games of [Nice Code Software](../Nice_Code_Software.md).[^bgw] It describes the game as follows:
> Originally produced for (and credited to) Power Joy Ltd. The player has to jump on the logs falling down the waterfall until they reach the top. The original version of the game features no audio whatsoever; a later revision adds music and sound effects.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$0D40` | PRG offset ÷ `$1000` → `$0D40000` |
| 6-7 | `$0F9A` | CHR offset word → `$0F9A000` (2bpp) or `$1F34000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$01` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_177_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_177_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Platform games*

[^bgw]: [Nice Code Software/8-bit plug & play console games (G-L)](https://bootleggames.fandom.com/wiki/Nice_Code_Software/8-bit_plug_%26_play_console_games_(G-L)#Jump-Jump), BootlegGames Wiki (text CC BY-SA 3.0).
