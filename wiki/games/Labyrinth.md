<table align="right"><tr><th colspan="2">Labyrinth</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_237_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>237</td></tr><tr><td><b>Menu</b></td><td>hidden (main list #222)</td></tr><tr><td><b>Genre</b></td><td>puzzle</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0EF0000</code> (16 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0F9C000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Labyrinth** (shown in the menu's name table as "LABYRINTH") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 237, and it is entry 222 of the main game list, past the menu's 220-game count, so the menu never shows it.

## Unused menu preview
<table align="left"><tr><td align="center"><img src="../images/Preview_237.png" width="256" alt="The preview picture the menu has for this game"><br><sub>The preview picture the menu has for this game</sub></td></tr></table>

The menu keeps a 64×64 preview picture for every launch record, and shows the one for the game under the cursor. This game is never on a menu page, so its picture is never shown. It was viewed by patching the menu's game list in an emulator. See [Unused content#Unused preview pictures](../Unused_content.md#unused-preview-pictures).
<br clear="all">

## Background
The BootlegGames Wiki lists *Labyrinth (Power Joy)* as a version of *Maze Maid*, one of the games of [Nice Code Software](../Nice_Code_Software.md).[^bgw] It describes the original game and this version as follows:
> A girl automatically walks until she stops at a sign. The player must navigate the girl through the maze according to the signs to get to the exit.

*Labyrinth (Power Joy)*:
> Basic title screen variant of *Maze Maid*; credited to Power Joy Ltd. This variant is considerably more common to find than the original Maze Maid version. On the original Power Joy systems/cartridges, the Labyrinth ROM used features partial PRG data for *Cannonade* tucked inside of its code (complete with an iNES header), presumably erroneously.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$05` | PRG size: 16 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$0EF0` | PRG offset ÷ `$1000` → `$0EF0000` |
| 6-7 | `$0F9C` | CHR offset word → `$0F9C000` (2bpp) or `$1F38000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$01` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_237_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_237_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)
- [Unused content](../Unused_content.md)

---
*Categories: Games, Puzzle games, Hidden games*

[^bgw]: [Nice Code Software/8-bit plug & play console games (M-O)](https://bootleggames.fandom.com/wiki/Nice_Code_Software/8-bit_plug_%26_play_console_games_(M-O)#Labyrinth_(Power_Joy)), BootlegGames Wiki (text CC BY-SA 3.0).
