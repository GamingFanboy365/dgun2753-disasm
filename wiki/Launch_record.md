A **launch record** is the 12-byte description of a game that the [game menu](Game_menu.md) of the
[My Arcade Gamer V Portable](My_Arcade_Gamer_V_Portable.md) uses to start it. There are 248 records, one per game name.
A table of pointers at ROM `$71145` gives the address of each; the game lists refer to games by
record number.

## Format

| Byte | Copied to | Meaning |
|---|---|---|
| 0 | `$410B` | PRG size. The game's program is 8 KiB × (`$40` >> value): 0 = 512 KiB, 1 = 256 KiB, 2 = 128 KiB, 3 = 64 KiB, 4 = 32 KiB, 5 = 16 KiB. |
| 1 | — | always 0 |
| 2 | `$201A` (low bits) | CHR window size |
| 3 | — | always 0 |
| 4-5 | `$4107-$410A`, `$4100`, `$412C` | PRG offset in the flash, in units of `$1000` (4 KiB) |
| 6-7 | `$2018`, `$201A`, `$4100`, `$412C` | CHR offset word, in units of `$1000` in 2bpp addressing |
| 8 | `$2012-$2015` | if non-zero, the first of four 1 KiB CHR banks to start with |
| 9 | `$2016-$2017` | if non-zero, the first of two 2 KiB CHR banks to start with |
| 10 | `$411D` | mapper mode (0 for every record on this system) |
| 11 | `$A000` | mirroring; if bit 4 is set, half the CHR word is left in `$FB` for the game |

## Example
Record 223, the hidden game [Dark Castle](games/Dark_Castle.md):
```

05 00 05 00  B4 0E B0 0E  00 00 00 01

```
- PRG size 5: 16 KiB
- PRG offset `$0EB4` × `$1000` = `$0EB4000`
- CHR word `$0EB0`: graphics at `$0EB0000`, just before the program
- mirroring 1

## The launcher
The launcher runs from RAM at `$0408` (it must, because it remaps the memory the menu runs from).
It splits the PRG offset into the 8 KiB bank registers and the outer bank bits, splits the CHR word
into `$4100`, `$2018` and `$201A`, writes 0 to `$411E` to turn [opcode encryption](Opcode_encryption.md) off, writes the PRG
address bits above 32 MiB to `$412C` and jumps through the game's reset vector at `$FFFC`.

## Records with no data
Records 0-4 describe 512 KiB games at `$380000-$5FFFFF`, an area that is erased in both dumps.
See [Unused content](Unused_content.md).

---
*Categories: Firmware*
