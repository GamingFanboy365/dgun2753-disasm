<table align="right"><tr><th colspan="2">Mirror Devil Word</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_184_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>184</td></tr><tr><td><b>Menu</b></td><td>menu #143</td></tr><tr><td><b>Genre</b></td><td>puzzle</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0D78000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0FAC000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Mirror Devil Word** (shown in the menu's name table as "MIRROR DEVIL WORD") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 184, and it is number 143 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the title screen reads "NATURE CLAN" and "MIRROR DEVIL WORLD" (the menu name is "Mirror Devil Word"), with a devil face in a red window, a blue mirror and "START". Before the stage, a screen shows a heart in a frame of green blocks, a ring of digits and a compass with N, E, S and W, and then "STAGE 1", "1P×3" and the score. In the game, a small character stands at the bottom of a green brick room with three mirrors in the wall; red devil faces appear in the mirrors from time to time, and a red ball bounces around the room. The bar at the top shows lives ("×3"), a "BONUS" number counting down from 999, and the score. Its goal was not worked out in these tests. See also [Island](Island.md) and [Pindable](Pindable.md), which carry the same "Nature Clan" label.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$0D78` | PRG offset ÷ `$1000` → `$0D78000` |
| 6-7 | `$0FAC` | CHR offset word → `$0FAC000` (2bpp) or `$1F58000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_184_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_184_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Puzzle games*
