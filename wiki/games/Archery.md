<table align="right"><tr><th colspan="2">Archery</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_085_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>85</td></tr><tr><td><b>Menu</b></td><td>menu #70</td></tr><tr><td><b>Genre</b></td><td>sports</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$175C000</code> (16 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$1758000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Archery** (shown in the menu's name table as "ARCHERY") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 85, and it is number 70 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the game starts straight away with no title screen: a yellow bird-like archer stands at the left edge of a pink field, and a round target moves up and down along the right edge. The top board reads "QUALIFY 2500" and has "1P" and "CPU" rows and scores for the "1st TRY", "2nd TRY" and "3rd TRY". Other panels show the arrows left, a "WIND" value with an up or down arrow, a picture of the target, an "ANGLE" reading in degrees, and a "SCORE" box. Pressing any direction on the D-pad shoots an arrow (one goes from the quiver), and A and B do nothing. The ANGLE reading climbs for as long as the direction is held: a press of about 5 frames left it at 2.46°, while holding for 40 frames or more took it to 9.23°. In one test the short press hit the target for 50 points, shown on the board and in the SCORE box, and the long hold missed (0 points), so how long the direction is held sets the angle the arrow flies at. The angle goes back to 0.00° once the arrow has landed. Start pauses the game ("PAUSED").

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$05` | PRG size: 16 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$175C` | PRG offset ÷ `$1000` → `$175C000` |
| 6-7 | `$0BAC` | CHR offset word → `$0BAC000` (2bpp) or `$1758000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_085_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_085_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Sports games*
