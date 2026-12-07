<table align="right"><tr><th colspan="2">Puzzle Blocks</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_066_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>66</td></tr><tr><td><b>Menu</b></td><td>none (unlisted)</td></tr><tr><td><b>Genre</b></td><td>puzzle</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$15B0000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$15A8000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Puzzle Blocks** (shown in the menu's name table as "PUZZLE BLOCKS") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 66, and it is not in any of the menu's game lists, so it cannot be selected.

## Unused menu preview
<table align="left"><tr><td align="center"><img src="../images/Preview_066.png" width="256" alt="The preview picture the menu has for this game"><br><sub>The preview picture the menu has for this game</sub></td></tr></table>

The menu keeps a 64×64 preview picture for every launch record, and shows the one for the game under the cursor. This game is never on a menu page, so its picture is never shown. It was viewed by patching the menu's game list in an emulator. See [Unused content#Unused preview pictures](../Unused_content.md#unused-preview-pictures).
<br clear="all">

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the game shows "STAGE 1", "1P × 3" and "TOTAL SCORE" before each stage. On the left is a pink board with several black shapes (silhouettes); on the right, a column of orange pieces made of small squares. The bar at the top shows "STAGE", "SCORE" and "CHANCE" (three hearts), and a coloured bar below it gets shorter over time, so it appears to be a timer. The player moves a magic-wand cursor over the board; in the attract demo an orange piece was placed into one of the silhouettes, so the goal appears to be to fill each silhouette with the matching piece. In these tests the wand moved but no piece could be picked up.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$05` | CHR size bits (written to `$201A`) |
| 4-5 | `$15B0` | PRG offset ÷ `$1000` → `$15B0000` |
| 6-7 | `$0AD4` | CHR offset word → `$0AD4000` (2bpp) or `$15A8000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_066_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_066_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)
- [Unused content](../Unused_content.md)

---
*Categories: Games, Puzzle games, Unlisted games*
