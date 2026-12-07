<table align="right"><tr><th colspan="2">Knock It</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_052_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>52</td></tr><tr><td><b>Menu</b></td><td>menu #40</td></tr><tr><td><b>Genre</b></td><td>action</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$1500000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$1300000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Knock It** (shown in the menu's name table as "KNOCK IT") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 52, and it is number 40 on the 220-game menu.

## Description
Whack-a-mole: characters pop out of holes in a fairground. (From the [Furbtendulator](../Furbtendulator.md) screenshots; the game has not been documented in detail yet.)

## Background
The BootlegGames Wiki lists *Knock It (VT03)* as a version of *Season Garden*, one of the games of [Nice Code Software](../Nice_Code_Software.md).[^bgw] It describes the original game and this version as follows:
> Originally produced for Power Joy Ltd (though the title screen features no direct credit). A Whack-a-Mole game with nine holes, controlled with a virtual hammer.

*Knock It (VT03)*:
> A VT03 conversion; the graphics are completely redrawn in comparison to the original. The seasonal aspect is largely removed, including blanking out the sun character.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$04` | CHR size bits (written to `$201A`) |
| 4-5 | `$1500` | PRG offset ÷ `$1000` → `$1500000` |
| 6-7 | `$0980` | CHR offset word → `$0980000` (2bpp) or `$1300000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_052_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_052_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Action games*

[^bgw]: [Nice Code Software/8-bit plug & play console games (Q-S)](https://bootleggames.fandom.com/wiki/Nice_Code_Software/8-bit_plug_%26_play_console_games_(Q-S)#Knock_It_(VT03)), BootlegGames Wiki (text CC BY-SA 3.0).
