<table align="right"><tr><th colspan="2">Speed Challenge</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_131_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>131</td></tr><tr><td><b>Menu</b></td><td>menu #199</td></tr><tr><td><b>Genre</b></td><td>racing</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0AC0000</code> (128 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0E68000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Speed Challenge** (shown in the menu's name table as "SPEED CHALLENGE") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 131, and it is number 199 on the 220-game menu.

## Description
A side-view race on a track; the title shows a Formula car. (From the [Furbtendulator](../Furbtendulator.md) screenshots; the game has not been documented in detail yet.)

## Background
The BootlegGames Wiki lists *Speed Challenge* among the games of [Nice Code Software](../Nice_Code_Software.md).[^bgw] It describes the game as follows:
> Originally produced for (and credited to) Power Joy Ltd. A top-down racing game similar to *Micro Machines*. The player races against four opponents; features varying background designs that alternate at random.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$02` | PRG size: 128 KiB (written to `$410B`) |
| 2 | `$04` | CHR size bits (written to `$201A`) |
| 4-5 | `$0AC0` | PRG offset ÷ `$1000` → `$0AC0000` |
| 6-7 | `$0E68` | CHR offset word → `$0E68000` (2bpp) or `$1CD0000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$01` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_131_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_131_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Racing games*

[^bgw]: [Nice Code Software/8-bit plug & play console games (Q-S)](https://bootleggames.fandom.com/wiki/Nice_Code_Software/8-bit_plug_%26_play_console_games_(Q-S)#Speed_Challenge), BootlegGames Wiki (text CC BY-SA 3.0).
