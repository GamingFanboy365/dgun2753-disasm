<table align="right"><tr><th colspan="2">Earth Fighter</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_090_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>90</td></tr><tr><td><b>Menu</b></td><td>menu #74</td></tr><tr><td><b>Genre</b></td><td>shooter</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$1774000</code> (16 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$16D0000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Earth Fighter** (shown in the menu's name table as "EARTH FIGHTER") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 90, and it is number 74 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the title screen shows "EARTH FIGHTER" over rows of coloured stars and the word "START", and pressing Start begins the game. The player controls a small yellow-green vehicle on a road at the bottom of the screen, which Left and Right move along the road. A fires shots upward at the enemies flying over the coast, such as round creatures with eyes on stalks, saucers and small birds. Each enemy hit added 10 points to the score at the top centre, and two small icons at the top left appear to be spare lives. Start pauses the game ("PAUSE").

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$05` | PRG size: 16 KiB (written to `$410B`) |
| 2 | `$05` | CHR size bits (written to `$201A`) |
| 4-5 | `$1774` | PRG offset ÷ `$1000` → `$1774000` |
| 6-7 | `$0B68` | CHR offset word → `$0B68000` (2bpp) or `$16D0000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_090_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_090_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Shooting games*
