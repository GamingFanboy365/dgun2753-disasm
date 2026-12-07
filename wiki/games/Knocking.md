<table align="right"><tr><th colspan="2">Knocking</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_051_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>51</td></tr><tr><td><b>Menu</b></td><td>menu #39</td></tr><tr><td><b>Genre</b></td><td>action</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$14F8000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$1708000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Knocking** (shown in the menu's name table as "KNOCKING") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 51, and it is number 39 on the 220-game menu.

## Description
A hammer game in the clouds; the title shows a mallet. (From the [Furbtendulator](../Furbtendulator.md) screenshots; the game has not been documented in detail yet.)

## Background
The BootlegGames Wiki lists *Knocking (VT03)* as a version of *Hit-Mouse*, one of the games of [Nice Code Software](../Nice_Code_Software.md).[^bgw] It describes the original game and this version as follows:
> *Whack-a-Mole* game with four holes. The player must hit "mice" (pink and purple moles) while avoiding hitting sprouts.

*Knocking (VT03)*:
> A VT03 conversion that features fully-redrawn graphics. The game now takes place above the clouds, with the player hitting monsters while avoiding hitting angels.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$05` | CHR size bits (written to `$201A`) |
| 4-5 | `$14F8` | PRG offset ÷ `$1000` → `$14F8000` |
| 6-7 | `$0B84` | CHR offset word → `$0B84000` (2bpp) or `$1708000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_051_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_051_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Action games*

[^bgw]: [Nice Code Software/8-bit plug & play console games (G-L)](https://bootleggames.fandom.com/wiki/Nice_Code_Software/8-bit_plug_%26_play_console_games_(G-L)#Knocking_(VT03)), BootlegGames Wiki (text CC BY-SA 3.0).
