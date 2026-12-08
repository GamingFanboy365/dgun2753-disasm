<table align="right"><tr><th colspan="2">UFO</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_081_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>81</td></tr><tr><td><b>Menu</b></td><td>menu #66</td></tr><tr><td><b>Genre</b></td><td>action</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$1680000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$1678000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**UFO** (shown in the menu's name table as "U F O") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 81, and it is number 66 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the title screen shows "UFO" over a flying saucer, with "start". Left alone, it switches to a demo in a dark starfield after a few seconds and back to the title later. Pressing Start on the title (not during the demo) shows "STAGE 01" and begins the game in the same dim starfield with faint planets. The corner shows a blue crystal with "×00" and a heart with "×03" (apparently lives).

The player is the small red ship that starts in the middle of the screen. It flies in all four directions with the D-pad, about two pixels a frame, and stops at the screen edges. A and B do nothing: pressing them changed nothing in the game's memory. Blue crystals, a blue saucer, an orange blob and small coloured balls drift about the screen. In one test the ship flew into the orange blob, broke up, and the heart counter dropped from 3 to 2, so the blob is a hazard; the crystal counter presumably counts crystals picked up. Start pauses the game ("PAUSE").

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$05` | CHR size bits (written to `$201A`) |
| 4-5 | `$1680` | PRG offset ÷ `$1000` → `$1680000` |
| 6-7 | `$0B3C` | CHR offset word → `$0B3C000` (2bpp) or `$1678000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_081_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_081_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Action games*
