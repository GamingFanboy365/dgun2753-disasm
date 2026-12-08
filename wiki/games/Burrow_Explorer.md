<table align="right"><tr><th colspan="2">Burrow Explorer</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_218_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>218</td></tr><tr><td><b>Menu</b></td><td>menu #175</td></tr><tr><td><b>Genre</b></td><td>action</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0E98000</code> (16 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0F3E000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Burrow Explorer** (shown in the menu's name table as "BURROW EXPLORER") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 218, and it is number 175 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the title screen reads "BURROW EXPLORER" with a small orange machine with a flame behind it above the title and "PRESS START BUTTON" below. Pressing Start shows "STAGE 1" and "1P×3", then the game screen, which is almost entirely black. Visible are the explorer near the bottom, a white beam of light in front of them, a small torch-like item, an egg- or bell-shaped icon in the top-left corner, a heart counter ("×03") and a clock counting down from 59. The explorer moves with the D-pad and the beam turns with them.

The darkness is part of the game, not an emulation fault. The tunnels are a maze drawn on the background, but the walls use a colour that the game's only palette sets to black, the same as the empty background. Every stage in the game's stage table uses that palette, and no code ever brightens it. With that colour changed to blue in a test copy, the maze shows up. The patch of mesh pattern inside the white beam matches the walls under it, so the beam is how the player sees the walls nearby. The goal of each stage was not worked out.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$05` | PRG size: 16 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$0E98` | PRG offset ÷ `$1000` → `$0E98000` |
| 6-7 | `$0F3E` | CHR offset word → `$0F3E000` (2bpp) or `$1E7C000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$01` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_218_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_218_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Action games*
