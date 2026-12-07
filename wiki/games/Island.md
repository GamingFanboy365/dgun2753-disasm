<table align="right"><tr><th colspan="2">Island</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_175_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>175</td></tr><tr><td><b>Menu</b></td><td>menu #135</td></tr><tr><td><b>Genre</b></td><td>platform</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0D30000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0F96000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Island** (shown in the menu's name table as "ISLAND") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 175, and it is number 135 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the title screen reads "NATURE CLAN" and "ISLAND", with a red creature sitting on an egg on a small island and "START" below; between title screens the game runs a demo. A quick press of Start did not begin the game, but holding Start for a moment (or pressing Select and then Start) did, showing "STAGE 1", "1P X 3" and the score. The player controls a small red creature on a plus-shaped green island surrounded by water. Eggs drop onto the island (their shadows appear first), and some of them hatch into white creatures that walk around; the player lost a life during one test, possibly to one of them. A heart counter at the top left shows the lives ("X3") and the score is at the top right; the demo earned points, possibly by knocking eggs off the island. See also [Pindable](Pindable.md) and [Mirror Devil Word](Mirror_Devil_Word.md), which carry the same "Nature Clan" label.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$0D30` | PRG offset ÷ `$1000` → `$0D30000` |
| 6-7 | `$0F96` | CHR offset word → `$0F96000` (2bpp) or `$1F2C000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_175_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_175_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Platform games*
