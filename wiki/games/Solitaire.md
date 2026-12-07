<table align="right"><tr><th colspan="2">Solitaire</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_200_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>200</td></tr><tr><td><b>Menu</b></td><td>menu #158</td></tr><tr><td><b>Genre</b></td><td>cards</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0DF8000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0FD6000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Solitaire** (shown in the menu's name table as "SOLITAIRE") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 200, and it is number 158 on the 220-game menu.

## Description
Solitaire (Klondike-style patience). (From the [Furbtendulator](../Furbtendulator.md) screenshots; the game has not been documented in detail yet.)

## Background
The BootlegGames Wiki lists *Solitaire* in the *Other casual games* section of its page on [Nice Code Software](../Nice_Code_Software.md)'s casino and casual games.[^bgw]
It describes this version as follows:
> Largely modeled after the classic Windows (pre-95) version(s). It is directly based on the Beijing XKD port of *Solitaire*, which was originally designed for Famiclone-based educational computer systems; it notably retains the specifications of a Subor 24-bit mouse for input, and uses the same music when the player completes a game.

*This entry was matched by name. Whether this record is exactly the version described has not been checked.*

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$0DF8` | PRG offset ÷ `$1000` → `$0DF8000` |
| 6-7 | `$0FD6` | CHR offset word → `$0FD6000` (2bpp) or `$1FAC000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_200_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_200_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Card games*

[^bgw]: [Nice Code Software/Casino and casual games](https://bootleggames.fandom.com/wiki/Nice_Code_Software/Casino_and_casual_games#Solitaire), BootlegGames Wiki (text CC BY-SA 3.0).
