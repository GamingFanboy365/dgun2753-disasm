<table align="right"><tr><th colspan="2">Ice Ocean</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_174_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>174</td></tr><tr><td><b>Menu</b></td><td>menu #134</td></tr><tr><td><b>Genre</b></td><td>action</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0D28000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0F92000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Ice Ocean** (shown in the menu's name table as "ICE OCEAN") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 174, and it is number 134 on the 220-game menu.

## Description
A side-scrolling game on an icy sea under a pink sky. (From the [Furbtendulator](../Furbtendulator.md) screenshots; the game has not been documented in detail yet.)

## Background
The BootlegGames Wiki lists *Ice Ocean* among the games of [Nice Code Software](../Nice_Code_Software.md).[^bgw] It describes the game as follows:
> Originally produced for Power Joy Ltd (though the title screen features no direct credit). Clone of Imagic's *No Escape!* for the Atari 2600.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$0D28` | PRG offset ÷ `$1000` → `$0D28000` |
| 6-7 | `$0F92` | CHR offset word → `$0F92000` (2bpp) or `$1F24000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$01` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_174_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_174_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Action games*

[^bgw]: [Nice Code Software/8-bit plug & play console games (G-L)](https://bootleggames.fandom.com/wiki/Nice_Code_Software/8-bit_plug_%26_play_console_games_(G-L)#Ice_Ocean), BootlegGames Wiki (text CC BY-SA 3.0).
