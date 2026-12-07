<table align="right"><tr><th colspan="2">Twin Cards</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_113_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>113</td></tr><tr><td><b>Menu</b></td><td>menu #96</td></tr><tr><td><b>Genre</b></td><td>puzzle</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$17FC000</code> (16 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$1668000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Twin Cards** (shown in the menu's name table as "TWIN CARDS") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 113, and it is number 96 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the title screen shows "TWIN CARDS" above a boy and a girl walking towards each other. Pressing Start shows "Stage 01" and "000000", then eight face-down blue cards in a diamond pattern inside a frame. The D-pad moves a red cursor between the cards, and B turns the selected card over to show an animal picture (a bear-like face and a rabbit were seen); A did nothing in the test. When two different pictures were turned up, both cards were turned back down, so the goal appears to be to find matching pairs. On the left are a robot face, which changes expression, and an alarm clock that slowly turns red, apparently a timer.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$05` | PRG size: 16 KiB (written to `$410B`) |
| 2 | `$05` | CHR size bits (written to `$201A`) |
| 4-5 | `$17FC` | PRG offset ÷ `$1000` → `$17FC000` |
| 6-7 | `$0B34` | CHR offset word → `$0B34000` (2bpp) or `$1668000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_113_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_113_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Puzzle games*
