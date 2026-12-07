<table align="right"><tr><th colspan="2">Spring Jester</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_075_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>75</td></tr><tr><td><b>Menu</b></td><td>menu #61</td></tr><tr><td><b>Genre</b></td><td>platform</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$1610000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$1608000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Spring Jester** (shown in the menu's name table as "SPRING JESTER") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 75, and it is number 61 on the 220-game menu.

## Description
A vertical climbing game; the title shows a jester on a spring. (From the [Furbtendulator](../Furbtendulator.md) screenshots; the game has not been documented in detail yet.)

## Background
The BootlegGames Wiki lists *Spring Jester (VT03)* as a version of *Power Robot*, one of the games of [Nice Code Software](../Nice_Code_Software.md).[^bgw] It describes the original game and this version as follows:
> Originally produced for (and credited to) Power Joy Ltd. The player controls a robot operated by a spring, and needs to jump on a series of vertical platforms to collect items. Levels are completed by passing certain score thresholds; the collectable items continuously respawn until the player reaches the required score.

*Spring Jester (VT03)*:
> A VT03 conversion that changes the robot into an ant. All graphics are completely redrawn, with the background changed to have cat-like face tiles.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$05` | CHR size bits (written to `$201A`) |
| 4-5 | `$1610` | PRG offset ÷ `$1000` → `$1610000` |
| 6-7 | `$0B04` | CHR offset word → `$0B04000` (2bpp) or `$1608000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_075_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_075_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Platform games*

[^bgw]: [Nice Code Software/8-bit plug & play console games (P)](https://bootleggames.fandom.com/wiki/Nice_Code_Software/8-bit_plug_%26_play_console_games_(P)#Spring_Jester_(VT03)), BootlegGames Wiki (text CC BY-SA 3.0).
