<table align="right"><tr><th colspan="2">War Zone</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_209_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>209</td></tr><tr><td><b>Menu</b></td><td>menu #166</td></tr><tr><td><b>Genre</b></td><td>maze</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0E40000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0FEC000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**War Zone** (shown in the menu's name table as "WAR ZONE") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 209, and it is number 166 on the 220-game menu.

## Gameplay
In [Furbtendulator](../Furbtendulator.md), the title screen shows "WAR ZONE" above a soldier with a large gun in front of a tank. Pressing Start shows "STAGE 01" and "PLAYER ATTACK", where Up and Down switch between "ATTACK" and "DEFEND" and Start begins the stage. On the attack side, the screen shows grey roads winding through green land up to a wall with two gun emplacements and a robot-like figure at the top, and the player's red helicopter flies along the bottom, moved with Left and Right. A number in a red box counts down from 0120. This matches a description of the game in which the player either attacks with soldiers sent from the air or defends with tanks, while the computer plays the other side.[^n1]

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$0E40` | PRG offset ÷ `$1000` → `$0E40000` |
| 6-7 | `$0FEC` | CHR offset word → `$0FEC000` (2bpp) or `$1FD8000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_209_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_209_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Maze games*

[^n1]: [War Zone](https://gamesdb.launchbox-app.com/games/details/416130-war-zone), LaunchBox Games Database.
