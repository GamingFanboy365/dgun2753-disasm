<table align="right"><tr><th colspan="2">Motorboat</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_058_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>58</td></tr><tr><td><b>Menu</b></td><td>menu #46</td></tr><tr><td><b>Genre</b></td><td>racing</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$1540000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$1730000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Motorboat** (shown in the menu's name table as "MOTORBOAT") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 58, and it is number 46 on the 220-game menu.

## Description
A vertical jet-ski race; the title shows a motorboat. (From the [Furbtendulator](../Furbtendulator.md) screenshots; the game has not been documented in detail yet.)

## Background
The BootlegGames Wiki lists *Motorboat (VT03)* as a version of *Fly on Cloud*, one of the games of [Nice Code Software](../Nice_Code_Software.md).[^bgw] It describes the original game and this version as follows:
> A fast-paced racing game where the player must reach the end of the track. The player controls a ship flying through the clouds, collecting coins while avoiding obstacles (such as flying birds and thunder clouds).

*Motorboat (VT03)*:
> A VT03 conversion; *Fly on Cloud*-based in gameplay. The graphics are completely redrawn compared to the 8-bit version(s).

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$05` | CHR size bits (written to `$201A`) |
| 4-5 | `$1540` | PRG offset ÷ `$1000` → `$1540000` |
| 6-7 | `$0B98` | CHR offset word → `$0B98000` (2bpp) or `$1730000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_058_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_058_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Racing games*

[^bgw]: [Nice Code Software/8-bit plug & play console games (F)](https://bootleggames.fandom.com/wiki/Nice_Code_Software/8-bit_plug_%26_play_console_games_(F)#Motorboat_(VT03)), BootlegGames Wiki (text CC BY-SA 3.0).
