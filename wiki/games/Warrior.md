<table align="right"><tr><th colspan="2">Warrior</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_083_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>83</td></tr><tr><td><b>Menu</b></td><td>menu #68</td></tr><tr><td><b>Genre</b></td><td>action</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$16A0000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$1698000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Warrior** (shown in the menu's name table as "WARRIOR") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 83, and it is number 68 on the 220-game menu.

## Description
A side-scrolling fighting game between two players over a rocky shore. (From the [Furbtendulator](../Furbtendulator.md) screenshots; the game has not been documented in detail yet.)

## Background
The BootlegGames Wiki lists *Warrior (VT03)* as a version of *Spider Man*, one of the games of [Nice Code Software](../Nice_Code_Software.md).[^bgw] It describes the original game and this version as follows:
> The player controls Spider-Man, and must shoot webs at enemies while swinging up a building. The game plays somewhat similar to *Saboteur*, but with greater control over the player.

*Warrior (VT03)*:
> A VT03 conversion; uses similar theming to *Rocketman*, but the graphics are completely redrawn in comparison. Uses a modified image of the *Mission: Impossible 2* film poster as its title screen.

*This entry was matched by name. Whether this record is exactly the version described has not been checked.*

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$05` | CHR size bits (written to `$201A`) |
| 4-5 | `$16A0` | PRG offset ÷ `$1000` → `$16A0000` |
| 6-7 | `$0B4C` | CHR offset word → `$0B4C000` (2bpp) or `$1698000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_083_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_083_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Action games*

[^bgw]: [Nice Code Software/8-bit plug & play console games (Q-S)](https://bootleggames.fandom.com/wiki/Nice_Code_Software/8-bit_plug_%26_play_console_games_(Q-S)#Warrior_(VT03)), BootlegGames Wiki (text CC BY-SA 3.0).
