<table align="right"><tr><th colspan="2">Vanguard</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_007_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>7</td></tr><tr><td><b>Menu</b></td><td>menu #5</td></tr><tr><td><b>Genre</b></td><td>shooter</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$1040000</code> (128 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$1260000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Vanguard** (shown in the menu's name table as "VANGUARD") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 7, and it is number 5 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), a demo plays first, then the title screen shows "VANGUARD" over a painting of a burning tank. Pressing Start shows "STAGE 1" with a grey drawing of a landscape, "1P×03" and "SCORE 000000". The game is an overhead tank game: the player's green tank starts at the bottom of a dirt field with fences, bunkers, crates, sandbags and tank traps, edged by forest, and the D-pad moves it in four directions. Blue enemy tanks come down from the top and fire green shells. [Vangvard](Vangvard.md) is another build of the same game with a different title screen.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$02` | PRG size: 128 KiB (written to `$410B`) |
| 2 | `$04` | CHR size bits (written to `$201A`) |
| 4-5 | `$1040` | PRG offset ÷ `$1000` → `$1040000` |
| 6-7 | `$0930` | CHR offset word → `$0930000` (2bpp) or `$1260000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_007_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_007_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Shooting games*
