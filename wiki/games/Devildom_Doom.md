<table align="right"><tr><th colspan="2">Devildom Doom</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_225_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>225</td></tr><tr><td><b>Menu</b></td><td>menu #182</td></tr><tr><td><b>Genre</b></td><td>puzzle</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0EBC000</code> (16 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0F5A000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Devildom Doom** (shown in the menu's name table as "DEVILDOM DOOM") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 225, and it is number 182 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the title screen shows "DEVILDOM DOOM" in orange letters and "START", and pressing Start begins the game. It is an overhead single-screen maze: walls made of orange, blue, green and pale-blue blocks inside an orange brick border, with a red devil, bats and a small bug-like creature moving through it. The player controls a small round brown character with the D-pad, and A fired a small spark ahead of it. An orange square with a sun symbol disappeared when the character walked over it, and a new one appeared elsewhere later, so it appears to be an item to collect. Start pauses the game.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$05` | PRG size: 16 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$0EBC` | PRG offset ÷ `$1000` → `$0EBC000` |
| 6-7 | `$0F5A` | CHR offset word → `$0F5A000` (2bpp) or `$1EB4000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$01` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_225_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_225_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Puzzle games*
