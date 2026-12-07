<table align="right"><tr><th colspan="2">Falling Blocks</th></tr><tr><td colspan="2" align="center"><img src="../images/Rec_160_title.png" width="256"><br><sub>Title screen</sub></td></tr><tr><td><b>Launch record</b></td><td>160</td></tr><tr><td><b>Menu</b></td><td>none (unlisted)</td></tr><tr><td><b>Genre</b></td><td>puzzle</td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0CB0000</code> (32 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0F64000</code></td></tr><tr><td><b>Data</b></td><td>present</td></tr></table>

**Falling Blocks** (shown in the menu's name table as "FALLING BLOCKS") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 160, and it is not in any of the menu's game lists, so it cannot be selected.

## Unused menu preview
<table align="left"><tr><td align="center"><img src="../images/Preview_160.png" width="256" alt="The preview picture the menu has for this game"><br><sub>The preview picture the menu has for this game</sub></td></tr></table>

The menu keeps a 64×64 preview picture for every launch record, and shows the one for the game under the cursor. This game is never on a menu page, so its picture is never shown. It was viewed by patching the menu's game list in an emulator. See [Unused content#Unused preview pictures](../Unused_content.md#unused-preview-pictures).
<br clear="all">

## Background
The BootlegGames Wiki lists *Falling Blocks (Power Joy)* as a version of *Pikachu ("Poké Tetris")*, one of the games of [Nice Code Software](../Nice_Code_Software.md).[^bgw] It describes the original game and this version as follows:
> *Pikachu*, also referred to as "*Poké Tetris*", is a clone of Tengen's NES version of *Tetris* themed after *Pokémon*. The game represents player 1 as Pikachu and player 2 as Jigglypuff (who is oddly lacking hair).

*Falling Blocks (Power Joy)*:
> Based on the *Elf* version. This variant removes the selection menu, and uses nontraditional-shaped pieces by default.

*This entry was matched by name. Whether this record is exactly the version described has not been checked.*

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$04` | PRG size: 32 KiB (written to `$410B`) |
| 2 | `$06` | CHR size bits (written to `$201A`) |
| 4-5 | `$0CB0` | PRG offset ÷ `$1000` → `$0CB0000` |
| 6-7 | `$0F64` | CHR offset word → `$0F64000` (2bpp) or `$1EC8000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$01` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Rec_160_title.png" width="192"><br><sub>Title screen</sub></td><td align="center" valign="top"><img src="../images/Rec_160_game.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)
- [Unused content](../Unused_content.md)

---
*Categories: Games, Puzzle games, Unlisted games*

[^bgw]: [Nice Code Software/8-bit plug & play console games (P)](https://bootleggames.fandom.com/wiki/Nice_Code_Software/8-bit_plug_%26_play_console_games_(P)#Falling_Blocks_(Power_Joy)), BootlegGames Wiki (text CC BY-SA 3.0).
