<table align="right"><tr><th colspan="2">Blocks World</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_144_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>144</td></tr><tr><td><b>Menu</b></td><td>none (unlisted)</td></tr><tr><td><b>Genre</b></td><td>puzzle</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0C28000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0F38000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Blocks World** (shown in the menu's name table as "BLOCKS WORLD") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 144, and it is not in any of the menu's game lists, so it cannot be selected.

## Unused menu preview
<table align="left"><tr><td align="center"><img src="../images/Preview_144.png" width="256" alt="The preview picture the menu has for this game"><br><sub>The preview picture the menu has for this game</sub></td></tr></table>

The menu keeps a 64×64 preview picture for every launch record, and shows the one for the game under the cursor. This game is never on a menu page, so its picture is never shown. It was viewed by patching the menu's game list in an emulator. See [Unused content#Unused preview pictures](../Unused_content.md#unused-preview-pictures).
<br clear="all">

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the title screen shows only "BLOCKS WORLD" in large letters made of yellow blocks; the game has no entry in the menu (see [Unused content](../Unused_content.md)). The title alternates with a demo in which pieces are taken from a column of shapes on the right and fitted into dark, oddly shaped holes in a green grid, which matches a description of the game as a puzzle where blocks are fitted into oddly shaped spaces.[^n1] The game only started after Start was pressed several times, showing "STAGE 1", "1P × 3" and "TOTAL SCORE 00000". During play the D-pad moves an arrow cursor over the board, and the top shows "LEVEL", "SCORE", "CHANCE" (three marks) and a time bar that slowly gets shorter. The cursor moves in steps of 8 pixels and can be taken over the column of pieces as well as the board. Start pauses ("PAUSE"). Tapping A, B or Select with the cursor on the board or on a piece in the column changed nothing in the game's memory. Holding A down made the cursor vanish, and nothing was picked up. How pieces are chosen and placed was not worked out.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$0C28` | PRG offset ÷ `$1000` → `$0C28000` |
| 6-7 | `$0F38` | CHR offset word → `$0F38000` (2bpp) or `$1E70000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_144_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_144_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)
- [Unused content](../Unused_content.md)

---
*Categories: Games, Puzzle games, Unlisted games*

[^n1]: [Blocks World](https://gamesdb.launchbox-app.com/games/details/412224-blocks-world), LaunchBox Games Database.
