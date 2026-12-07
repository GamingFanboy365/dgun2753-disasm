<table align="right"><tr><th colspan="2">Roulette</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_070_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>70</td></tr><tr><td><b>Menu</b></td><td>none (unlisted)</td></tr><tr><td><b>Genre</b></td><td>casino</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$15E0000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$1210000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Roulette** (shown in the menu's name table as "ROULETTE") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 70, and it is not in any of the menu's game lists, so it cannot be selected.

## Unused menu preview
<table align="left"><tr><td align="center"><img src="../images/Preview_070.png" width="256" alt="The preview picture the menu has for this game"><br><sub>The preview picture the menu has for this game</sub></td></tr></table>

The menu keeps a 64×64 preview picture for every launch record, and shows the one for the game under the cursor. This game is never on a menu page, so its picture is never shown. It was viewed by patching the menu's game list in an emulator. See [Unused content#Unused preview pictures](../Unused_content.md#unused-preview-pictures).
<br clear="all">

## Background
The BootlegGames Wiki lists *Roulette (VT32)* in the *Techno Source casino games* section of its page on [Nice Code Software](../Nice_Code_Software.md)'s casino and casual games.[^bgw]
It describes that group of games as follows:
> A set of casino and card simulation games were released as part of a few plug and play systems sold by Techno Source between 2004 and 2005.

and this version:
> VT32 conversion of the "alternate" revision of the game. Likely originates from a VT03 conversion.

*This entry was matched by name. Whether this record is exactly the version described has not been checked.*

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$00` | CHR size bits (written to `$201A`) |
| 4-5 | `$15E0` | PRG offset ÷ `$1000` → `$15E0000` |
| 6-7 | `$0908` | CHR offset word → `$0908000` (2bpp) or `$1210000` (4bpp) |
| 8-9 | `$24` `$84` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_070_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_070_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)
- [Unused content](../Unused_content.md)

---
*Categories: Games, Casino games, Unlisted games*

[^bgw]: [Nice Code Software/Casino and casual games](https://bootleggames.fandom.com/wiki/Nice_Code_Software/Casino_and_casual_games#Roulette_(VT32)), BootlegGames Wiki (text CC BY-SA 3.0).
