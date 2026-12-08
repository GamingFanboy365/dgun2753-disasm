<table align="right"><tr><th colspan="2">Danger Bridge</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_154_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>154</td></tr><tr><td><b>Menu</b></td><td>menu #115</td></tr><tr><td><b>Genre</b></td><td>puzzle</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0C78000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0EAC000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Danger Bridge** (shown in the menu's name table as "DANGER BRIDGE") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 154, and it is number 115 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the title screen reads "DANGER BRIDGE" on a light blue background with a pattern of blue figures. After Start, "STAGE 01" appears over the game screen, which shows a structure of orange girders over water. Little people in mushroom-shaped hats walk along the girders from the top. A panel on the right has a smiling face and a sad face, each with a counter, and two pairs of left and right arrows.

The pink blocks between the girders are bridge pieces, in two rows, and the two arrow pairs stand for the two rows. Up and Down choose a row (the chosen pair of arrows is lit) and Left and Right slide all the blocks in that row sideways by one girder (48 pixels). A walker who reaches a gap with no block in it falls into the water, and the sad-face counter goes up: in one test, sliding the upper blocks away from the left-hand column dropped the walker standing there and set the counter to 01. So the player has to keep the blocks under the walkers as they come down; the smiling-face counter presumably counts the walkers who get across. An orange creature moves around near the water.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$05` | CHR size bits (written to `$201A`) |
| 4-5 | `$0C78` | PRG offset ÷ `$1000` → `$0C78000` |
| 6-7 | `$0EAC` | CHR offset word → `$0EAC000` (2bpp) or `$1D58000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$01` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_154_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_154_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Puzzle games*
