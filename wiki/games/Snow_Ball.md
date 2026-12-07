<table align="right"><tr><th colspan="2">Snow Ball</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_072_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>72</td></tr><tr><td><b>Menu</b></td><td>menu #58</td></tr><tr><td><b>Genre</b></td><td>puzzle</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$15F0000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$17E0000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Snow Ball** (shown in the menu's name table as "SNOW BALL") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 72, and it is number 58 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the title screen reads "snowball" in blue, with a green creature pushing a large snowball, and the options "NEW GAME" and "STAGE 01". The game is a Sokoban-style puzzle: the creature stands in a small maze of blue blocks with several green snowballs and the same number of black holes. Pushing a snowball into a hole fills it, and the counter at the top right counts the "MOVES", while "STAGE01" is shown at the top left. The goal appears to be to push every snowball into a hole.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$15F0` | PRG offset ÷ `$1000` → `$15F0000` |
| 6-7 | `$0BF0` | CHR offset word → `$0BF0000` (2bpp) or `$17E0000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_072_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_072_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Puzzle games*
