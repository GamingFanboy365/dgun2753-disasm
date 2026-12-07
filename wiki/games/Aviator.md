<table align="right"><tr><th colspan="2">Aviator</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_022_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>22</td></tr><tr><td><b>Menu</b></td><td>none (unlisted)</td></tr><tr><td><b>Genre</b></td><td>shooter</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$1380000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$1378000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Aviator** (shown in the menu's name table as "AVIATOR") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 22, and it is not in any of the menu's game lists, so it cannot be selected.

## Unused menu preview
<table align="left"><tr><td align="center"><img src="../images/Preview_022.png" width="256" alt="The preview picture the menu has for this game"><br><sub>The preview picture the menu has for this game</sub></td></tr></table>

The menu keeps a 64×64 preview picture for every launch record, and shows the one for the game under the cursor. This game is never on a menu page, so its picture is never shown. It was viewed by patching the menu's game list in an emulator. See [Unused content#Unused preview pictures](../Unused_content.md#unused-preview-pictures).
<br clear="all">

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the title sequence includes a 3-D stone corridor and a screen showing a blond man in sunglasses between stone pillars, with the word "AVIATOR"; the game has no entry in the menu (see [Unused content](../Unused_content.md)). After Start, the player controls that blond man in a red suit, flying sideways over a scrolling landscape of hills, bushes and stone towers. He can be steered in all directions, and A fires shots ahead of him. Shooting the birds that fly at him gives 10 points each. The top bar shows the lives (starting at "1P×5") and "SCORE", and a "STAGE 1" screen with the lives left appears after each lost life. The first stage appears to end at a castle with red roofs.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$05` | CHR size bits (written to `$201A`) |
| 4-5 | `$1380` | PRG offset ÷ `$1000` → `$1380000` |
| 6-7 | `$09BC` | CHR offset word → `$09BC000` (2bpp) or `$1378000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_022_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_022_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)
- [Unused content](../Unused_content.md)

---
*Categories: Games, Shooting games, Unlisted games*
