''For the other game named Jumping Kid, see [Jumping Kid (record 49)](Jumping_Kid_%28record_49%29.md).''

<table align="right"><tr><th colspan="2">Jumping Kid</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_176_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>176</td></tr><tr><td><b>Menu</b></td><td>none (unlisted)</td></tr><tr><td><b>Genre</b></td><td>platform</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0D38000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0F98000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Jumping Kid** (shown in the menu's name table as "JUMPING KID") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 176, and it is not in any of the menu's game lists, so it cannot be selected.

## Unused menu preview
<table align="left"><tr><td align="center"><img src="../images/Preview_176.png" width="256" alt="The preview picture the menu has for this game"><br><sub>The preview picture the menu has for this game</sub></td></tr></table>

The menu keeps a 64×64 preview picture for every launch record, and shows the one for the game under the cursor. This game is never on a menu page, so its picture is never shown. It was viewed by patching the menu's game list in an emulator. See [Unused content#Unused preview pictures](../Unused_content.md#unused-preview-pictures).
<br clear="all">

## Background
The BootlegGames Wiki lists *Amusement Park: Jumping Kid* among the games of [Nice Code Software](../Nice_Code_Software.md).[^bgw] It describes the game as follows:
> Originally produced for (and credited to) Power Joy Ltd. A game where the player controls a child that has to jump over various kinds of animals (frogs, elephants, dogs, etc.) in each level. Its gameplay is comparable to the second level of *Circus Charlie*, likely by intention given the "Amusement Park" name.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$0D38` | PRG offset ÷ `$1000` → `$0D38000` |
| 6-7 | `$0F98` | CHR offset word → `$0F98000` (2bpp) or `$1F30000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_176_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_176_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)
- [Unused content](../Unused_content.md)

---
*Categories: Games, Platform games, Unlisted games*

[^bgw]: [Nice Code Software/8-bit plug & play console games (0-A)](https://bootleggames.fandom.com/wiki/Nice_Code_Software/8-bit_plug_%26_play_console_games_(0-A)#Amusement_Park%3A_Jumping_Kid), BootlegGames Wiki (text CC BY-SA 3.0).
