<table align="right"><tr><th colspan="2">Triple Jump</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_112_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>112</td></tr><tr><td><b>Menu</b></td><td>menu #95</td></tr><tr><td><b>Genre</b></td><td>sports</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$17F8000</code> (16 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$17F4000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Triple Jump** (shown in the menu's name table as "TRIPLE JUMP") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 112, and it is number 95 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), this game has no title screen; it starts on the stadium screen used by the [Track and field games](../Track_and_field_games.md), with "QUALIFY 15m00", "1P" and "CPU", rows for the 1st, 2nd and 3rd "TRY", a "POWER" bar in cm/sec and a "TRIPLE JUMP" banner. The athlete stands on a pink run-up track, with an angle box reading "20°". Tapping A quickly makes the athlete run while the POWER figure rises (to about 700 cm/sec in one test), and the screen scrolls towards the take-off line. Running over the line without jumping gives "FOUL". As in [Long Jump](Long_Jump.md), pressing Up near the line makes the athlete take off: in one test the angle box showed 36° and the distance counter reached 01m93, but the athlete then fell and the try was marked "FOUL", so how to chain the hop, step and jump was not worked out. Start pauses the game.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$05` | PRG size: 16 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$17F8` | PRG offset ÷ `$1000` → `$17F8000` |
| 6-7 | `$0BFA` | CHR offset word → `$0BFA000` (2bpp) or `$17F4000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_112_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_112_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Sports games*
