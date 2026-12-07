<table align="right"><tr><th colspan="2">Got On</th></tr><tr><td colspan="2" align="center"><img src="../images/Preview_002.png" width="256"><br><sub>Unused menu preview</sub></td></tr><tr><td><b>Launch record</b></td><td>2</td></tr><tr><td><b>Menu</b></td><td>none (unlisted)</td></tr><tr><td><b>Genre</b></td><td></td></tr><tr><td><b>Program (PRG)</b></td><td><code>$0400000</code> (512 KiB)</td></tr><tr><td><b>Graphics (CHR)</b></td><td><code>$0200000</code></td></tr><tr><td><b>Data</b></td><td>erased</td></tr></table>

**Got On** (shown in the menu's name table as "GOT ON") is a game on the [My Arcade Gamer V Portable](../My_Arcade_Gamer_V_Portable.md). Its [launch record](../Launch_record.md) is number 2, and it is not in any of the menu's game lists, so it cannot be selected.

The record points at ROM `$0400000`, but that area of the flash is erased in both known dumps, so the game is not on the system. Launching it gives a black screen. See [Unused content](../Unused_content.md).

## Unused menu preview
The menu keeps a 64×64 preview picture for every launch record, and shows the one for the game under the cursor. This game is never on a menu page, so its picture is never shown. It was viewed by patching the menu's game list in an emulator. See [Unused content#Unused preview pictures](../Unused_content.md#unused-preview-pictures). The picture is the only part of the game left on the flash.

## Technical data

| Byte | Value | Meaning |
|---|---|---|
| 0 | `$00` | PRG size: 512 KiB (written to `$410B`) |
| 2 | `$00` | CHR size bits (written to `$201A`) |
| 4-5 | `$0400` | PRG offset ÷ `$1000` → `$0400000` |
| 6-7 | `$0200` | CHR offset word → `$0200000` (2bpp) or `$0400000` (4bpp) |
| 8-9 | `$00` `$00` | initial CHR banks (0 = keep MMC3 defaults) |
| 10 | `$00` | mapper mode (`$411D`) |
| 11 | `$10` | mirroring (`$A000`); bit 4: CHR word ÷ 2 is left in `$FB` for the game |

## Gallery

<table><tr><td align="center" valign="top"><img src="../images/Preview_002.png" width="192"><br><sub>About 40 seconds in</sub></td></tr></table>

## See also
- [List of games](../List_of_games.md)
- [Launch record](../Launch_record.md)
- [Unused content](../Unused_content.md)

---
*Categories: Games, Unlisted games, Missing games*
