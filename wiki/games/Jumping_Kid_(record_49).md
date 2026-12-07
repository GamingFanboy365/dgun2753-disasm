''For the other game named Jumping Kid, see [Jumping Kid (record 176)](Jumping_Kid_%28record_176%29.md).''

<table align="right"><tr><th colspan="2">Jumping Kid</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_049_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>49</td></tr><tr><td><b>Menu</b></td><td>menu #37</td></tr><tr><td><b>Genre</b></td><td>platform</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$14E8000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$1290000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Jumping Kid** (shown in the menu's name table as "JUMPING KID") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 49, and it is number 37 on the 220-game menu.

## Description
A side-scrolling amusement-park platformer ("Amusement Park Jumping Kid"). (From the [Furbtendulator](../Furbtendulator.md) screenshots; the game has not been documented in detail yet.)

## Background
The BootlegGames Wiki lists *Amusement Park: Jumping Kid (VT03)* as a version of *Amusement Park: Jumping Kid*, one of the games of [Nice Code Software](../Nice_Code_Software.md).[^bgw] It describes the original game and this version as follows:
> Originally produced for (and credited to) Power Joy Ltd. A game where the player controls a child that has to jump over various kinds of animals (frogs, elephants, dogs, etc.) in each level. Its gameplay is comparable to the second level of *Circus Charlie*, likely by intention given the "Amusement Park" name.

*Amusement Park: Jumping Kid (VT03)*:
> VT03 conversion of the game with a different, static title screen and completely different in-game graphics. This version of the game seems to utilize the VT03's extra sound channel in its music track.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$04` | CHR size bits (written to `$201A`) |
| 4-5 | `$14E8` | PRG offset ÷ `$1000` → `$14E8000` |
| 6-7 | `$0948` | CHR offset word → `$0948000` (2bpp) or `$1290000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_049_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_049_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Platform games*

[^bgw]: [Nice Code Software/8-bit plug & play console games (0-A)](https://bootleggames.fandom.com/wiki/Nice_Code_Software/8-bit_plug_%26_play_console_games_(0-A)#Amusement_Park%3A_Jumping_Kid_(VT03)), BootlegGames Wiki (text CC BY-SA 3.0).
