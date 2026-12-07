<table align="right"><tr><th colspan="2">Hard Mission</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_014_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>14</td></tr><tr><td><b>Menu</b></td><td>none (unlisted)</td></tr><tr><td><b>Genre</b></td><td>shooter</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$11E0000</code> (64 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$12A0000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Hard Mission** (shown in the menu's name table as "HARD MISSION") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 14, and it is not in any of the menu's game lists, so it cannot be selected.

## Unused menu preview
<table align="left"><tr><td align="center"><img src="../images/Preview_014.png" width="256" alt="The preview picture the menu has for this game"><br><sub>The preview picture the menu has for this game</sub></td></tr></table>

The menu keeps a 64×64 preview picture for every launch record, and shows the one for the game under the cursor. This game is never on a menu page, so its picture is never shown. It was viewed by patching the menu's game list in an emulator. See [Unused content#Unused preview pictures](../Unused_content.md#unused-preview-pictures).
<br clear="all">

## Gameplay
In [Furbtendulator](../Furbtendulator.md), this game has no title screen: it starts in play as soon as it is launched. It is a vertical shooter over a blue metal lattice between two green walls, with saucers, drones and small ships as enemies. The player's ship at the bottom moves in all directions with the D-pad and A fires; shooting enemies raised the score to 500 within about seven seconds. The bar at the bottom shows a ship icon with "×3" (lives), a row of six orange pips that changed during play, and "SCORE". Start pauses the game ("PAUSE"). The game is not on any menu list; see [Hidden games](../Hidden_games.md).

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$03` | PRG size: 64 KiB (written to `$410B`) |
| 2 | `$04` | CHR size bits (written to `$201A`) |
| 4-5 | `$11E0` | PRG offset ÷ `$1000` → `$11E0000` |
| 6-7 | `$0950` | CHR offset word → `$0950000` (2bpp) or `$12A0000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_014_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_014_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)
- [Unused content](../Unused_content.md)

---
*Categories: Games, Shooting games, Unlisted games*
