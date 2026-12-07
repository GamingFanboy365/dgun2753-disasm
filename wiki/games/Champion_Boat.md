<table align="right"><tr><th colspan="2">Champion Boat</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_009_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>9</td></tr><tr><td><b>Menu</b></td><td>menu #7</td></tr><tr><td><b>Genre</b></td><td>racing</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$1130000</code> (64 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$1120000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Champion Boat** (shown in the menu's name table as "CHAMPION BOAT") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 9, and it is number 7 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the title screen shows a colourful speedboat with the words "CHAMPION BOAT" and "START". After Start, four boats line up at a starting line beside a set of lights, on a winding water course around grassy islands seen from above. The player's red boat moves when A is held and is steered with the D-pad; with only B held, it did not leave the start. Each boat has a position label ("1st", "2nd" and so on). A "STATE" gauge in the top-left corner starts at 100% and dropped to 060% after the boat hit the banks, so it appears to show damage. Start pauses the race ("PAUSE").

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$03` | PRG size: 64 KiB (written to `$410B`) |
| 2 | `$04` | CHR size bits (written to `$201A`) |
| 4-5 | `$1130` | PRG offset ÷ `$1000` → `$1130000` |
| 6-7 | `$0890` | CHR offset word → `$0890000` (2bpp) or `$1120000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_009_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_009_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Racing games*
