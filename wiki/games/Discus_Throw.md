<table align="right"><tr><th colspan="2">Discus Throw</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_089_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>89</td></tr><tr><td><b>Menu</b></td><td>menu #73</td></tr><tr><td><b>Genre</b></td><td>sports</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$1770000</code> (16 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$176C000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Discus Throw** (shown in the menu's name table as "DISCUS THROW") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 89, and it is number 73 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), this game has no title screen; it starts on the stadium screen used by the [Track and field games](../Track_and_field_games.md), with "QUALIFY 64m50", "1P" and "CPU", rows for the 1st, 2nd and 3rd "TRY", a "POWER" bar and a "DISCUS PUT" banner. The athlete is a panda standing in the throwing circle, with an angle box reading "20°". Pressing A starts the panda turning, and tapping A or B quickly fills the POWER bar. As in [Shot Put](Shot_Put.md), a short press of Right followed by holding Up throws the discus: while Up is held the angle box rises from 20° (to 44° and then 70°), and the distance counter climbed to 16m86 in one test, short of the qualifying mark. Without the Right press, or with Left instead, the panda kept turning and did not throw; one such attempt ended with "FOUL" and the game moved on to the "2nd TRY". Start pauses the game.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$05` | PRG size: 16 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$1770` | PRG offset ÷ `$1000` → `$1770000` |
| 6-7 | `$0BB6` | CHR offset word → `$0BB6000` (2bpp) or `$176C000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_089_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_089_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Sports games*
