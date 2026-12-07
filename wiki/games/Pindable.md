<table align="right"><tr><th colspan="2">Pindable</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_188_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>188</td></tr><tr><td><b>Menu</b></td><td>menu #147</td></tr><tr><td><b>Genre</b></td><td>action</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0D98000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0FB6000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Pindable** (shown in the menu's name table as "PINDABLE") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 188, and it is number 147 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the title screen reads "NATURE CLAN" and "PINDABLE", with the subtitle "CRYSTAL BALL"; Start shows "STAGE 1", "1P × 3" and the score. The player controls a round purple creature on an orange floor edged with rows of blue balls. The playing area is larger than the screen and scrolls as the creature moves left and right. Green balls sit in corners made of blue balls, and blue sparkling enemies drift around; the player lost a life during the tests. The bar at the top shows "1 P" lives, a "TIME" counter that counts down from 999, and "SCORE". See also [Island](Island.md) and [Mirror Devil Word](Mirror_Devil_Word.md), which carry the same "Nature Clan" label.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$0D98` | PRG offset ÷ `$1000` → `$0D98000` |
| 6-7 | `$0FB6` | CHR offset word → `$0FB6000` (2bpp) or `$1F6C000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_188_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_188_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Action games*
