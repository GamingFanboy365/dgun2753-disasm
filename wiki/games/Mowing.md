<table align="right"><tr><th colspan="2">Mowing</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_186_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>186</td></tr><tr><td><b>Menu</b></td><td>menu #145</td></tr><tr><td><b>Genre</b></td><td>action</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0D88000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0FB0000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Mowing** (shown in the menu's name table as "MOWING") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 186, and it is number 145 on the 220-game menu.

## Description
An overhead lawn-mowing game. (From the [Furbtendulator](../Furbtendulator.md) screenshots; the game has not been documented in detail yet.)

## Background
The BootlegGames Wiki lists *Mowing* among the games of [Nice Code Software](../Nice_Code_Software.md).[^bgw] It describes the game as follows:
> Originally produced for (and credited to) Power Joy Ltd. The player controls a lawn mower, and must fully mow every inch of the lawn. The player must avoid running into a bulldog (which is actually Muttley from *Wacky Races*), who defeats the player upon contact; as well as moles that spring up from beneath the ground.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$0D88` | PRG offset ÷ `$1000` → `$0D88000` |
| 6-7 | `$0FB0` | CHR offset word → `$0FB0000` (2bpp) or `$1F60000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_186_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_186_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Action games*

[^bgw]: [Nice Code Software/8-bit plug & play console games (M-O)](https://bootleggames.fandom.com/wiki/Nice_Code_Software/8-bit_plug_%26_play_console_games_(M-O)#Mowing), BootlegGames Wiki (text CC BY-SA 3.0).
