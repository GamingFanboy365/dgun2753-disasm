<table align="right"><tr><th colspan="2">Sky Dreamer</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_015_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>15</td></tr><tr><td><b>Menu</b></td><td>menu #216</td></tr><tr><td><b>Genre</b></td><td>platform</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$1220000</code> (64 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$1310000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Sky Dreamer** (shown in the menu's name table as "SKY DREAMER") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 15, and it is number 216 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the title screen reads "Sky Dreamer" in striped letters in front of a floating island, with a red round creature bouncing on top of it. Start shows "STAGE 1" with the lives (3) and a heart counter (00). The player controls the red creature, which wears goggles, among floating grass islands in the sky, with trees, fences, a hot-air balloon and a rainbow. A makes it jump high, and the screen scrolls up and down to follow it; a spiky hedgehog-like enemy walks along the lower platforms. The top left shows a red bar, the lives and the heart counter, which appears to count collected items.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$03` | PRG size: 64 KiB (written to `$410B`) |
| 2 | `$04` | CHR size bits (written to `$201A`) |
| 4-5 | `$1220` | PRG offset ÷ `$1000` → `$1220000` |
| 6-7 | `$0988` | CHR offset word → `$0988000` (2bpp) or `$1310000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_015_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_015_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Platform games*
