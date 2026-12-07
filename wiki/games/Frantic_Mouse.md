<table align="right"><tr><th colspan="2">Frantic Mouse</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_228_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>228</td></tr><tr><td><b>Menu</b></td><td>menu #185</td></tr><tr><td><b>Genre</b></td><td>action</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0ECC000</code> (16 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0F70000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Frantic Mouse** (shown in the menu's name table as "FRANTIC MOUSE") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 228, and it is number 185 on the 220-game menu.

## Description
A mouse game in the sky among clouds and leaves. (From the [Furbtendulator](../Furbtendulator.md) screenshots; the game has not been documented in detail yet.)

## Background
The BootlegGames Wiki lists *Frantic Mouse* among the games of [Nice Code Software](../Nice_Code_Software.md).[^bgw] It describes the game as follows:
> A game where the player controls a mouse, and has to jump from the cloud they are standing on to a set amount of clouds above them. The clouds' patterns are randomized, and may appear stationary, move horizontally, or move diagonally.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$05` | PRG size: 16 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$0ECC` | PRG offset ÷ `$1000` → `$0ECC000` |
| 6-7 | `$0F70` | CHR offset word → `$0F70000` (2bpp) or `$1EE0000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$01` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_228_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_228_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Action games*

[^bgw]: [Nice Code Software/8-bit plug & play console games (F)](https://bootleggames.fandom.com/wiki/Nice_Code_Software/8-bit_plug_%26_play_console_games_(F)#Frantic_Mouse), BootlegGames Wiki (text CC BY-SA 3.0).
