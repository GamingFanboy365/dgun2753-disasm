<table align="right"><tr><th colspan="2">Shark</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_106_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>106</td></tr><tr><td><b>Menu</b></td><td>menu #89</td></tr><tr><td><b>Genre</b></td><td>action</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$17CC000</code> (16 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$12D0000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Shark** (shown in the menu's name table as "SHARK") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 106, and it is number 89 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the title screen reads "SHARK" in blue letters around a shark, with "START" below. The game shows an underwater reef full of seaweed and rocks, with a dark shark, small orange fish, a crab walking along the sea bed and a small white figure near the bottom. The player is a small orange-and-white fish that starts in the middle-left of the screen and swims in all four directions with the D-pad, about a pixel a frame; A and B did nothing in the tests. Swimming into one of the plain orange fish eats it: the fish vanishes in a white ring and the number at the top right, the score, goes up by 100. The number at the top left starts at 5 and went down to 4 in a longer test, so it is probably the player's lives; the shark is presumably what takes them. The game runs on the same engine as [Hexapod War](Hexapod_War.md): in both, the player starts at the same spot, moves at the same speed and has its position at the same addresses in RAM.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$05` | PRG size: 16 KiB (written to `$410B`) |
| 2 | `$04` | CHR size bits (written to `$201A`) |
| 4-5 | `$17CC` | PRG offset ÷ `$1000` → `$17CC000` |
| 6-7 | `$0968` | CHR offset word → `$0968000` (2bpp) or `$12D0000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_106_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_106_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Action games*
