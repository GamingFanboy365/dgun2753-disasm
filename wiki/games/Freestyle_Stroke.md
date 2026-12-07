<table align="right"><tr><th colspan="2">Freestyle Stroke</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_037_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>37</td></tr><tr><td><b>Menu</b></td><td>menu #25</td></tr><tr><td><b>Genre</b></td><td>sports</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$1440000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$11A0000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Freestyle Stroke** (shown in the menu's name table as "FREESTYLE STROKE") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 37, and it is number 25 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), this game has no title screen; it starts on the swimming screen used by the [Track and field games](../Track_and_field_games.md), with "QUALIFY 14sec00", "1P" and "CPU", a race clock, "CPU" and "1UP" bars with small hearts, and a "100METER FREESTYLE" banner. The pool has two lanes: the computer's swimmer starts at once in the upper lane, while the player's panda waits on a starting block in the lower lane. After pressing A and then pressing Left and Right in turn, the player's swimmer dived in and moved slowly along its lane, while distance markers (15, 20, 25 ...) scrolled past. The race clock appeared to start as soon as the game was launched.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$04` | CHR size bits (written to `$201A`) |
| 4-5 | `$1440` | PRG offset ÷ `$1000` → `$1440000` |
| 6-7 | `$08D0` | CHR offset word → `$08D0000` (2bpp) or `$11A0000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_037_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_037_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Sports games*
