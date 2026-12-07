<table align="right"><tr><th colspan="2">Repair Urgently</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_067_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>67</td></tr><tr><td><b>Menu</b></td><td>menu #54</td></tr><tr><td><b>Genre</b></td><td>racing</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$15C0000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$15B8000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Repair Urgently** (shown in the menu's name table as "REPAIR URGENTLY") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 67, and it is number 54 on the 220-game menu.

## Description
A car game with a road map and a side view of a purple car. (From the [Furbtendulator](../Furbtendulator.md) screenshots; the game has not been documented in detail yet.)

## Background
The BootlegGames Wiki lists *Repair Urgently (VT03)* as a version of *Road Worker*, one of the games of [Nice Code Software](../Nice_Code_Software.md).[^bgw] It describes the original game and this version as follows:
> Originally produced for Power Joy Ltd (though the title screen features no direct credit). The player must repair the broken parts of the road - using the selection of parts at the bottom of the screen - to allow a van to pass through.

*Repair Urgently (VT03)*:
> A VT03 conversion; the graphics are completely redrawn in comparison to the original.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$05` | CHR size bits (written to `$201A`) |
| 4-5 | `$15C0` | PRG offset ÷ `$1000` → `$15C0000` |
| 6-7 | `$0ADC` | CHR offset word → `$0ADC000` (2bpp) or `$15B8000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_067_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_067_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Racing games*

[^bgw]: [Nice Code Software/8-bit plug & play console games (Q-S)](https://bootleggames.fandom.com/wiki/Nice_Code_Software/8-bit_plug_%26_play_console_games_(Q-S)#Repair_Urgently_(VT03)), BootlegGames Wiki (text CC BY-SA 3.0).
