<table align="right"><tr><th colspan="2">Crazy Eightes</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_152_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>152</td></tr><tr><td><b>Menu</b></td><td>none (unlisted)</td></tr><tr><td><b>Genre</b></td><td>cards</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0C68000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0F50000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Crazy Eightes** (shown in the menu's name table as "CRAZY EIGHTES") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 152, and it is not in any of the menu's game lists, so it cannot be selected.

## Unused menu preview
<table align="left"><tr><td align="center"><img src="../images/Preview_152.png" width="256" alt="The preview picture the menu has for this game"><br><sub>The preview picture the menu has for this game</sub></td></tr></table>

The menu keeps a 64×64 preview picture for every launch record, and shows the one for the game under the cursor. This game is never on a menu page, so its picture is never shown. It was viewed by patching the menu's game list in an emulator. See [Unused content#Unused preview pictures](../Unused_content.md#unused-preview-pictures).
<br clear="all">

## Background
The BootlegGames Wiki lists *Crazy Eights* in the *Techno Source casual games* section of its page on [Nice Code Software](../Nice_Code_Software.md)'s casino and casual games.[^bgw]
It describes that group of games as follows:
> A series of casual games that were released on a few plug & play models by Techno Source in 2005. These include the "Hoyle Family TV Gaming System" (11-in-1) and the "Sudoku TV Gaming System" (6-in-1); an alternate "Hoyle TV Mahjong Plus Solitaire" console was also announced, but was seemingly canceled.

and this version:
> The original Techno Source version opens with a settings menu, and lists each player's score in the far corners of the screen. The variant with added music appears to be based on an earlier build of the game; lacking the options screen (with "Start" and "Home" buttons appearing in its place), and having the players' score counters placed somewhat haphazardly on the screen.

*This entry was matched by name. Whether this record is exactly the version described has not been checked.*

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$0C68` | PRG offset ÷ `$1000` → `$0C68000` |
| 6-7 | `$0F50` | CHR offset word → `$0F50000` (2bpp) or `$1EA0000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_152_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_152_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)
- [Unused content](../Unused_content.md)

---
*Categories: Games, Card games, Unlisted games*

[^bgw]: [Nice Code Software/Casino and casual games](https://bootleggames.fandom.com/wiki/Nice_Code_Software/Casino_and_casual_games#Crazy_Eights), BootlegGames Wiki (text CC BY-SA 3.0).
