<table align="right"><tr><th colspan="2">Aether Mission</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_135_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>135</td></tr><tr><td><b>Menu</b></td><td>menu #98</td></tr><tr><td><b>Genre</b></td><td>shooter</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0BA0000</code> (64 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0E78000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Aether Mission** (shown in the menu's name table as "AETHER MISSION") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 135, and it is number 98 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the title screen reads "AETHER MISSION" over a large blue jet, with "START" below, and it alternates with a demo marked "DEMO". Pressing Start while the title is showing begins the game. The player's white jet flies up a scrolling starfield, moving left and right near the bottom of the screen and firing upward with A. Enemies include diamond-shaped objects, small red and purple fighters, and a larger green bat-winged craft, and shooting one gave 75 points. The panel at the bottom shows the lives (×3), a striped energy bar, and the score.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$03` | PRG size: 64 KiB (written to `$410B`) |
| 2 | `$05` | CHR size bits (written to `$201A`) |
| 4-5 | `$0BA0` | PRG offset ÷ `$1000` → `$0BA0000` |
| 6-7 | `$0E78` | CHR offset word → `$0E78000` (2bpp) or `$1CF0000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$01` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_135_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_135_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Shooting games*
