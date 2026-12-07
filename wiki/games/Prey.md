<table align="right"><tr><th colspan="2">Prey</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_064_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>64</td></tr><tr><td><b>Menu</b></td><td>menu #52</td></tr><tr><td><b>Genre</b></td><td>shooter</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$1590000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$1588000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Prey** (shown in the menu's name table as "PREY") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 64, and it is number 52 on the 220-game menu.

## Description
A helicopter game over desert hills. (From the [Furbtendulator](../Furbtendulator.md) screenshots; the game has not been documented in detail yet.)

## Background
The BootlegGames Wiki lists *Prey! (VT03)* as a version of *Submarine*, one of the games of [Nice Code Software](../Nice_Code_Software.md).[^bgw] It describes the original game and this version as follows:
> The player controls a submarine, shooting down at enemy submarines while avoiding the other enemies' missiles. What appears to be the original release features a purple skyline with dark blue water; the player's submarine is partly submerged in the water.

*Prey! (VT03)*:
> A VT03 conversion that changes the player to a red helicopter shooting down military trucks.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$05` | CHR size bits (written to `$201A`) |
| 4-5 | `$1590` | PRG offset ÷ `$1000` → `$1590000` |
| 6-7 | `$0AC4` | CHR offset word → `$0AC4000` (2bpp) or `$1588000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_064_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_064_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Shooting games*

[^bgw]: [Nice Code Software/8-bit plug & play console games (Q-S)](https://bootleggames.fandom.com/wiki/Nice_Code_Software/8-bit_plug_%26_play_console_games_(Q-S)#Prey%21_(VT03)), BootlegGames Wiki (text CC BY-SA 3.0).
