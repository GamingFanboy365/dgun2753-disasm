<table align="right"><tr><th colspan="2">Curly Monkey</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_010_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>10</td></tr><tr><td><b>Menu</b></td><td>menu #8</td></tr><tr><td><b>Genre</b></td><td>platform</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$1160000</code> (64 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$1150000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Curly Monkey** (shown in the menu's name table as "CURLY MONKEY") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 10, and it is number 8 on the 220-game menu.

## Description
A side-scrolling platformer in a forest of tall trees. (From the [Furbtendulator](../Furbtendulator.md) screenshots; the game has not been documented in detail yet.)

## Background
Curly Monkey was made by Nice Code Software, a developer of games for plug & play
systems.[^bg-ce]
It is described as a side-scrolling platformer in which a monkey jumps between platforms
and throws a boomerang at enemies, written for the VT03 chip.[^bg-ce][^n2]
The sequel, [Curly Monkey2](Curly_Monkey2.md), is also on this system. See [Curly Monkey (series)](../Curly_Monkey_%28series%29.md).

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$03` | PRG size: 64 KiB (written to `$410B`) |
| 2 | `$04` | CHR size bits (written to `$201A`) |
| 4-5 | `$1160` | PRG offset ÷ `$1000` → `$1160000` |
| 6-7 | `$08A8` | CHR offset word → `$08A8000` (2bpp) or `$1150000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_010_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_010_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Platform games*

[^bg-ce]: [Nice Code Software/8-bit plug & play console games (C-E)](https://bootleggames.fandom.com/wiki/Nice_Code_Software/8-bit_plug_%26_play_console_games_(C-E)), BootlegGames Wiki.
[^n2]: [Curly Monkey (VT03, Bootleg)](https://www.spriters-resource.com/plug_play/curlymonkeyvt03bootleg/page-1/), The Spriters Resource.
