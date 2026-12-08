<table align="right"><tr><th colspan="2">Wonder Ball</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_212_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>212</td></tr><tr><td><b>Menu</b></td><td>menu #169</td></tr><tr><td><b>Genre</b></td><td>action</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0E58000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0FF2000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Wonder Ball** (shown in the menu's name table as "WONDER BALL") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 212, and it is number 169 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the title screen reads "WONDER BALL" in a lit frame with a brown bear and an orange bear, and "PRESS START BUTTON". Pressing Start shows "STAGE 1", "1P × 3" and "TOTAL TIME 00: 00", then a square board with four orange holes and four dark red holes around a star-shaped hole in the middle, with crescent and star shapes between them. A brown bear sits at the bottom left and an orange bear at the bottom right, with tall gauges on each side (one green bar is filled), and a clock under the board counts up. Red and orange balls come out of the middle hole and roll into the holes around it. Each ball rolls out to one of the holes, rests there for a little under a second and then goes back to the middle. Pressing A while a ball is resting in a hole scores it: "100" appears in the hole and the brown bear at the bottom left reacts. Pressing A while the ball is still rolling, or pressing B or the D-pad, did nothing in the tests, so the game is about timing the A button. Start pauses the game ("PAUSE"). What the orange bear and the two gauges stand for, and whether the colour of a ball matters, was not worked out.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$0E58` | PRG offset ÷ `$1000` → `$0E58000` |
| 6-7 | `$0FF2` | CHR offset word → `$0FF2000` (2bpp) or `$1FE4000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_212_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_212_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Action games*
