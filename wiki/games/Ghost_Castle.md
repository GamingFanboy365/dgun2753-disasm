<table align="right"><tr><th colspan="2">Ghost Castle</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_166_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>166</td></tr><tr><td><b>Menu</b></td><td>menu #126</td></tr><tr><td><b>Genre</b></td><td>platform</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0CE8000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0F7A000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Ghost Castle** (shown in the menu's name table as "GHOST CASTLE") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 166, and it is number 126 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the title screen shows "GHOST CASTLE" beside a black castle in front of a blue moon, with a small bat and "START". Pressing Start shows "STAGE 01" and "SCORE 0000000", then a cross-section of the castle with five floors joined by staircases. The player is a small green-clad hero holding a weapon raised, who walks along a floor with Left and Right, while blue and purple hooded ghosts move across the floors and use the stairs. The panel at the bottom shows "PLAYER" with a health bar, a row of bat icons and the score. What A and B do could not be seen in these short tests; Start pauses the game.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$0CE8` | PRG offset ÷ `$1000` → `$0CE8000` |
| 6-7 | `$0F7A` | CHR offset word → `$0F7A000` (2bpp) or `$1EF4000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_166_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_166_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Platform games*
