<table align="right"><tr><th colspan="2">Cut Fruit</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_118_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>118</td></tr><tr><td><b>Menu</b></td><td>menu #2</td></tr><tr><td><b>Genre</b></td><td>action</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0300000</code> (512 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0180000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Cut Fruit** (shown in the menu's name table as "CUT FRUIT") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 118, and it is number 2 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the title screen reads "CUT FRUIT" next to a running ninja, above a large ornate gate. After Start, the player controls a ninja standing on the ground in front of a forest while fruit (apples, oranges, pears, bananas and melons) are thrown up into the sky. Left and Right move the ninja, and A swings his sword. Cutting a piece of fruit adds one to the counter at the top left, and the number 3 at the top right appears to be the lives. Bombs are sometimes thrown up along with the fruit and appear to be something to avoid.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$00` | PRG size: 512 KiB (written to `$410B`) |
| 2 | `$00` | CHR size bits (written to `$201A`) |
| 4-5 | `$0300` | PRG offset ÷ `$1000` → `$0300000` |
| 6-7 | `$0180` | CHR offset word → `$0180000` (2bpp) or `$0300000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$10` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_118_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_118_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Action games*
