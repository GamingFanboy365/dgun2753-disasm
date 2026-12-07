<table align="right"><tr><th colspan="2">Metro Mania</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_183_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>183</td></tr><tr><td><b>Menu</b></td><td>menu #142</td></tr><tr><td><b>Genre</b></td><td>racing</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0D70000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0BE0000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Metro Mania** (shown in the menu's name table as "METRO MANIA") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 183, and it is number 142 on the 220-game menu.

## Description
An overhead car race with a fuel gauge; the title shows a red sports car. (From the [Furbtendulator](../Furbtendulator.md) screenshots; the game has not been documented in detail yet.)

## Background
The BootlegGames Wiki lists *Metro Mania (Power Joy)* as a version of *Hot Racing*, one of the games of [Nice Code Software](../Nice_Code_Software.md).[^bgw] It describes the original game and this version as follows:
> A *Road Fighter* clone. The player can choose a variety of vehicles and ride them in different levels.

*Metro Mania (Power Joy)*:
> Basic title screen variant of *Hot Racing*; still says "Hot Rucing" in the selection menu. Credited to Power Joy Ltd.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$02` | CHR size bits (written to `$201A`) |
| 4-5 | `$0D70` | PRG offset ÷ `$1000` → `$0D70000` |
| 6-7 | `$0BE0` | CHR offset word → `$0BE0000` (2bpp) or `$17C0000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_183_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_183_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Racing games*

[^bgw]: [Nice Code Software/8-bit plug & play console games (G-L)](https://bootleggames.fandom.com/wiki/Nice_Code_Software/8-bit_plug_%26_play_console_games_(G-L)#Metro_Mania_(Power_Joy)), BootlegGames Wiki (text CC BY-SA 3.0).
