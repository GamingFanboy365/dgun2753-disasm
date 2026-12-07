<table align="right"><tr><th colspan="2">Rural Goblin</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_243_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>243</td></tr><tr><td><b>Menu</b></td><td>menu #202</td></tr><tr><td><b>Genre</b></td><td>action</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0F10000</code> (16 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0FCA000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Rural Goblin** (shown in the menu's name table as "RURAL GOBLIN") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 243, and it is number 202 on the 220-game menu.

## Description
Whack-a-mole in a garden; the title shows a goblin. (From the [Furbtendulator](../Furbtendulator.md) screenshots; the game has not been documented in detail yet.)

## Background
The BootlegGames Wiki lists *Rural Goblin* among the games of [Nice Code Software](../Nice_Code_Software.md).[^bgw] It describes the game as follows:
> A *Whack-a-Mole* game with twelve holes; the player must hit masked characters while avoiding hitting flowers. The player hits the A button to whack holes on the lefthand side, and hits the B button for the righthand side.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$05` | PRG size: 16 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$0F10` | PRG offset ÷ `$1000` → `$0F10000` |
| 6-7 | `$0FCA` | CHR offset word → `$0FCA000` (2bpp) or `$1F94000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_243_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_243_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Action games*

[^bgw]: [Nice Code Software/8-bit plug & play console games (Q-S)](https://bootleggames.fandom.com/wiki/Nice_Code_Software/8-bit_plug_%26_play_console_games_(Q-S)#Rural_Goblin), BootlegGames Wiki (text CC BY-SA 3.0).
