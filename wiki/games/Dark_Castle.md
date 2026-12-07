<table align="right"><tr><th colspan="2">Dark Castle</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_223_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>223</td></tr><tr><td><b>Menu</b></td><td>hidden (main list #225)</td></tr><tr><td><b>Genre</b></td><td>maze</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0EB4000</code> (16 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0EB0000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Dark Castle** (shown in the menu's name table as "DARK CASTLE") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 223, and it is entry 225 of the main game list, past the menu's 220-game count, so the menu never shows it.

## Unused menu preview
<table align="left"><tr><td align="center"><img src="../images/Preview_223.png" width="256" alt="The preview picture the menu has for this game"><br><sub>The preview picture the menu has for this game</sub></td></tr></table>

The menu keeps a 64×64 preview picture for every launch record, and shows the one for the game under the cursor. This game is never on a menu page, so its picture is never shown. It was viewed by patching the menu's game list in an emulator. See [Unused content#Unused preview pictures](../Unused_content.md#unused-preview-pictures).
<br clear="all">

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the title screen reads "Dark Castle" in red over a hooded figure holding a staff, rather than a witch on a broom. The game is hidden from the normal menu (see [Unused content](../Unused_content.md)). After Start, the player controls a small man in a maze of dark green bushes, seen from above, that also holds a green castle. Green dragons and other creatures roam the maze, and red items and bonus numbers (such as "20" and "50") appear in it. The player moved with the D-pad but only slowly, and A appeared to fire a small shot. The display shows a score ("000") and the lives (starting at 5 and going down during play), and the maze layout changed after each life.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$05` | PRG size: 16 KiB (written to `$410B`) |
| 2 | `$05` | CHR size bits (written to `$201A`) |
| 4-5 | `$0EB4` | PRG offset ÷ `$1000` → `$0EB4000` |
| 6-7 | `$0EB0` | CHR offset word → `$0EB0000` (2bpp) or `$1D60000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$01` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_223_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_223_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)
- [Unused content](../Unused_content.md)

---
*Categories: Games, Maze games, Hidden games*
