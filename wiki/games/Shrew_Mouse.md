<table align="right"><tr><th colspan="2">Shrew Mouse</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_245_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>245</td></tr><tr><td><b>Menu</b></td><td>hidden (main list #221)</td></tr><tr><td><b>Genre</b></td><td>action</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0F1C000</code> (16 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0FD4000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Shrew Mouse** (shown in the menu's name table as "SHREW MOUSE") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 245, and it is entry 221 of the main game list, past the menu's 220-game count, so the menu never shows it.

## Unused menu preview
<table align="left"><tr><td align="center"><img src="../images/Preview_245.png" width="256" alt="The preview picture the menu has for this game"><br><sub>The preview picture the menu has for this game</sub></td></tr></table>

The menu keeps a 64×64 preview picture for every launch record, and shows the one for the game under the cursor. This game is never on a menu page, so its picture is never shown. It was viewed by patching the menu's game list in an emulator. See [Unused content#Unused preview pictures](../Unused_content.md#unused-preview-pictures).
<br clear="all">

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the title screen reads "SHREW MOUSE" over a waving cartoon mouse. Next comes an options screen with "SPEED FASTEST", "SELECT GAME" (1 to 8) and "HOW MANY ROUNDS" (1 to 9); A confirms each choice. The game itself is a light-cycle game in a walled arena: four lines (white, red, blue and green) grow across the screen, each leaving a solid trail behind it, and a line stops when it runs into a trail or wall. A row at the bottom counts the rounds won by each colour. The goal appears to be to last longer than the other lines.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$05` | PRG size: 16 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$0F1C` | PRG offset ÷ `$1000` → `$0F1C000` |
| 6-7 | `$0FD4` | CHR offset word → `$0FD4000` (2bpp) or `$1FA8000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_245_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_245_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)
- [Unused content](../Unused_content.md)

---
*Categories: Games, Action games, Hidden games*
