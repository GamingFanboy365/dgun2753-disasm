<table align="right"><tr><th colspan="2">Heroes Mice</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_043_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>43</td></tr><tr><td><b>Menu</b></td><td>menu #31</td></tr><tr><td><b>Genre</b></td><td>platform</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$1490000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$1488000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Heroes Mice** (shown in the menu's name table as "HEROES MICE") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 43, and it is number 31 on the 220-game menu.

## Description
A side-scrolling platformer with mice over a river and a farm. (From the [Furbtendulator](../Furbtendulator.md) screenshots; the game has not been documented in detail yet.)

## Background
The BootlegGames Wiki lists *Heroes Mice (VT03)* as a version of *Mouse Hero*, one of the games of [Nice Code Software](../Nice_Code_Software.md).[^bgw] It describes the original game and this version as follows:
> Originally produced for Power Joy Ltd (though the title screen features no direct credit). The player controls two mice holding a trampoline, and has to catch all the tied-up mice falling in the level to let them fall down to safety.

*Heroes Mice (VT03)*:
> A VT03 conversion; the graphics are completely redrawn in comparison to the original. The wolf-like character is changed to a cat, and the captured mice are changed to hamsters and a white creature wearing a hairbow.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$05` | CHR size bits (written to `$201A`) |
| 4-5 | `$1490` | PRG offset ÷ `$1000` → `$1490000` |
| 6-7 | `$0A44` | CHR offset word → `$0A44000` (2bpp) or `$1488000` (4bpp) |
| 8-9 | `$04` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$00` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_043_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_043_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)

---
*Categories: Games, Platform games*

[^bgw]: [Nice Code Software/8-bit plug & play console games (M-O)](https://bootleggames.fandom.com/wiki/Nice_Code_Software/8-bit_plug_%26_play_console_games_(M-O)#Heroes_Mice_(VT03)), BootlegGames Wiki (text CC BY-SA 3.0).
