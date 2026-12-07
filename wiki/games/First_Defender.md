<table align="right"><tr><th colspan="2">First Defender</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_227_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>227</td></tr><tr><td><b>Menu</b></td><td>hidden (main list #224)</td></tr><tr><td><b>Genre</b></td><td>shooter</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0EC8000</code> (16 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0F6A000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**First Defender** (shown in the menu's name table as "FIRST DEFENDER") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 227, and it is entry 224 of the main game list, past the menu's 220-game count, so the menu never shows it.

## Unused menu preview
<table align="left"><tr><td align="center"><img src="../images/Preview_227.png" width="256" alt="The preview picture the menu has for this game"><br><sub>The preview picture the menu has for this game</sub></td></tr></table>

The menu keeps a 64×64 preview picture for every launch record, and shows the one for the game under the cursor. This game is never on a menu page, so its picture is never shown. It was viewed by patching the menu's game list in an emulator. See [Unused content#Unused preview pictures](../Unused_content.md#unused-preview-pictures).
<br clear="all">

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the title screen shows "FIRST DEFENDER" with part of the Earth and a brown flying saucer, and pressing Start begins the game. It plays like *Space Invaders*: four rows of six aliens (white saucers, purple bat-like ships, yellow round ships and brown octopus-like ships) sit above three purple shields. The player's orange cannon at the bottom moves with Left and Right and A fires upward, while the aliens drop shots and a red saucer sometimes crosses the top of the screen. "1×" is shown at the bottom right, and when the cannon was hit a "0000" score and a row of small icons briefly appeared at the bottom. Start pauses the game. The game is one of the [Hidden games](../Hidden_games.md).

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$05` | PRG size: 16 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$0EC8` | PRG offset ÷ `$1000` → `$0EC8000` |
| 6-7 | `$0F6A` | CHR offset word → `$0F6A000` (2bpp) or `$1ED4000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$01` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_227_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_227_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)
- [Unused content](../Unused_content.md)

---
*Categories: Games, Shooting games, Hidden games*
