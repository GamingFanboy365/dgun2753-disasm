<table align="right"><tr><th colspan="2">The Hacker</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_125_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>125</td></tr><tr><td><b>Menu</b></td><td>none (unlisted)</td></tr><tr><td><b>Genre</b></td><td>platform</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0980000</code> (256 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$09C0000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**The Hacker** (shown in the menu's name table as "THE HACKER") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 125, and it is not in any of the menu's game lists, so it cannot be selected.

## Unused menu preview
<table align="left"><tr><td align="center"><img src="../images/Preview_125.png" width="256" alt="The preview picture the menu has for this game"><br><sub>The preview picture the menu has for this game</sub></td></tr></table>

The menu keeps a 64×64 preview picture for every launch record, and shows the one for the game under the cursor. This game is never on a menu page, so its picture is never shown. It was viewed by patching the menu's game list in an emulator. See [Unused content#Unused preview pictures](../Unused_content.md#unused-preview-pictures).
<br clear="all">

## Gameplay
This game is not listed in the menu (see [Hidden games](../Hidden_games.md)). In [Furbtendulator](../Furbtendulator.md), the title screen shows "The Hacker" above a dark silhouette of a long-haired figure in a coat on a green background, with "START". It is a side-scrolling platformer with the same screen layout and counters as [Super Hero](Super_Hero.md): the player is a man in black and white who runs along green girders over brown machinery, with Right moving forward and A jumping. Orange discs float in the air and raise the disc counter when touched, and an orange jellyfish-like creature floats near the path. The bar at the bottom shows the disc count, "TIME" counting down from about 290 and "×05" (lives); falling into a gap between girders cost a life.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$01` | PRG size: 256 KiB (written to `$410B`) |
| 2 | `$00` | CHR size bits (written to `$201A`) |
| 4-5 | `$0980` | PRG offset ÷ `$1000` → `$0980000` |
| 6-7 | `$09C0` | CHR offset word → `$09C0000` (2bpp) or `$1380000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$01` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_125_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_125_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)
- [Unused content](../Unused_content.md)

---
*Categories: Games, Platform games, Unlisted games*
