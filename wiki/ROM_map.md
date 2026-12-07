The [My Arcade Gamer V Portable](My_Arcade_Gamer_V_Portable.md) stores everything in one 32 MiB flash chip. Because the [VT32](VT32.md)
uses a "OneBus" design, program and graphics data share the same chip. This page summarises
`docs/rommap.md`, which `tools/catalog.py` generates from a dump.

## Overview (set 1)

| Contents | Size | Share |
|---|---|---|
| Game programs (PRG) | 11.1 MiB | 34.8% |
| Game graphics (CHR, extent estimated) | 8.0 MiB | 24.9% |
| Erased (`$FF`) | 11.0 MiB | 34.5% |
| PCM sound samples | 1.3 MiB | 4.0% |
| Menu graphics | 448 KiB | 1.4% |
| Menu program and data | 64 KiB | 0.2% |
| [Factory test mode](Factory_test_mode.md) program and font | 24 KiB | 0.1% |
| Not yet identified | 80 KiB | 0.2% |

More than a third of the chip is empty, including 2.5 MiB at `$380000-$5FFFFF` where five
missing games should be (see [Hidden games](Hidden_games.md)).

## Landmarks

| Address | Contents |
|---|---|
| `$0000000-$006FFFF` | menu tile graphics |
| `$008C000-$009BFFF`, `$00EC000-$00EFFFF` | more tile graphics, in the graphics window of the [unused product picker](Unused_content.md#unused-menu-states); probably leftovers of its missing graphics |
| `$0070000-$007BFFF` | menu data: screens, game lists, names, [launch records](Launch_record.md), preview pictures |
| `$007C000-$007FFFF` | menu program (encrypted, see [opcode encryption](Opcode_encryption.md)) |
| `$0100000` onwards | games, each with its graphics and program |
| `$0380000-$05FFFFF` | erased: where records 0-4 point |
| `$1880000-$19C6FFF` | the menu's sound: three 8-bit PCM samples (menu music, cursor sound and an [unused sample](Unused_content.md#unused-sound-sample)) |
| `$1FFA000-$1FFBFFF` | font for the test program |
| `$1FFC000-$1FFFFFF` | [factory test mode](Factory_test_mode.md) program |

## Finding a game's data
A game's [launch record](Launch_record.md) gives its program offset in 4 KiB units. Its graphics offset is a word in
4 KiB units of 2bpp addressing; a game that switches to 4bpp graphics reads from twice that address.
The catalogue tool picks whichever of the two holds data that is not another game's program.

---
*Categories: Hardware*
