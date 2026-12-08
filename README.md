# My Arcade Gamer V Portable (DGUN-2573) disassembly

A disassembly of the firmware of dreamGEAR's **My Arcade Gamer V Portable
Gaming System** (DGUN-2573), a 220-in-1 handheld built on V.R. Technology's
**VT32** "NES-on-a-chip". The source here reassembles into a flash image that is
byte-identical to both known dumps (MAME `dgun2573` and `dgun2573a`).

It also covers:

* every game on the flash ([docs/games.md](docs/games.md)),
* what each part of the 32 MiB flash holds ([docs/rommap.md](docs/rommap.md)),
* the content the menu never shows ([docs/unused.md](docs/unused.md)),
* a wiki about the system and its games ([wiki/](wiki/README.md)).

## Progress

<!-- progress:start -->
**Overall: 100.0%** `██████████████████████████████`

| Area | Progress | % | Detail |
|---|---|---:|---|
| ROM contents identified | `████████████████████` | 100.0% | 0 of 32 MiB unidentified |
| Firmware reassembles byte-for-byte | `████████████████████` | 100.0% | 3 of 3 parts (set 1 menu, set 2 menu, test program); SHA-1 checked by build.py |
| Firmware routines named | `████████████████████` | 100.0% | 226 of 226 called routines |
| Menu data decoded (vs. raw hex) | `████████████████████` |  99.9% | 71 of 49,152 bytes still raw hex |
| Launch records catalogued and booted | `████████████████████` | 100.0% | 248 of 248 |
| Wiki articles written | `████████████████████` | 100.0% | 16 of 16 topic pages; 248 of 248 game pages, 248 with more than a stub |

_Weights: rom 15, build 20, names 15, data 15, games 15, wiki 20. Regenerate with `python3 tools/progress.py`._
<!-- progress:end -->

## Highlights

* **28 games the menu never shows.** 23 of them are complete and playable:
  6 entries past the menu's 220-game count and 17 records that no list uses.
  The other 5 point at an erased area of the flash. See
  [docs/unused.md](docs/unused.md).
* **A hidden factory test program** in the last 16 KiB of the flash. Hold
  A + B + Start on the game menu to open it. Inside it is an unused test
  menu, a flash checksum whose result is never shown, two hidden staff
  credits (programmer and sound), and unused drivers for a keyboard, a
  mouse and a serial memory chip.
* **Preview pictures for all 28 unshown games**, including the 5 whose
  program data is gone. The menu's preview table covers every record.
* **Fake "888888 in 1" counts.** The single-game product settings claim
  888,888 or 999,999 games and would fill the list with random repeats.
* **Five single-game product versions** of the menu (*Cut Fruit*,
  *Jan Ken Punch*, *Sketchpad*, *Pick Apples*, *Frog Home*), plus an unused
  product-picker screen.
* **Unused code to boot from a second flash chip or an external cartridge.**
* **An unused PCM recording.** The menu's music and cursor sound are 8-bit
  samples on the VT32's PCM channels; a third sample (481,599 bytes at
  `$1950000`) is in the sound table but never played. By ear it is
  "The Fox (What Does the Fox Say?)" (Ylvis, 2013)
  ([docs/unused.md](docs/unused.md#unused-pcm-sample)).

## Layout

| Path | What |
|---|---|
| `src/menu/` | Set 1 menu bank (ROM `$70000-$7FFFF`): `code.s` (the encrypted 16 KiB program at `$C000`) and `data.s` (tables and graphics). |
| `src/menu_set2/` | The same for set 2, the older dump. |
| `src/test/` | The factory test program (ROM `$1FFC000-$1FFFFFF`). |
| `build.py` | Reassembles the firmware into your dump and checks the SHA-1. |
| `tools/asm6502.py` | The assembler used by `build.py` (no outside dependencies). |
| `tools/gen_menu_asm.py`, `tools/gen_menu_data.py` | Regenerate `src/` from a dump, using `tools/labels/`, `tools/entries/` and `tools/static/`. |
| `tools/catalog.py` | Writes `docs/games.md` and `docs/rommap.md`. |
| `tools/bootgame.py` | Boots any launch record, including hidden ones, and saves screenshots. |
| `tools/gen_wiki.py` | Writes the per-game wiki pages. |
| `tools/progress.py` | Updates the progress table above. |
| `tools/furb/vt32-chr16.patch` | Fix that lets Furbtendulator run VT32 games. |
| `docs/` | Technical notes. |
| `wiki/` | Wiki articles in GitHub Markdown; start at [wiki/README.md](wiki/README.md). `pandoc -f gfm -t mediawiki` converts a page to MediaWiki markup. |

## Building

You need Python 3 and your own dumps of the flash. ROMs are not included.

```bash
python3 build.py --set1 myarcadegamerportable_s29gl256p10tfi01_0001227e.bin --set2 myarcadegamerportabledreamgear_s29gl256p10tfi01_0001227e.bin
```

The menu and test program are assembled from `src/` and written over the
dump, and the SHA-1 is checked against MAME's:

| Set | MAME name | SHA-1 |
|---|---|---|
| 1 (newer) | `dgun2573` | `76a18458922e39abe1982f05f184babb5e65acf2` |
| 2 (older) | `dgun2573a` | `c0119a13a47a5b784d0b834d1451973ff0b4a84f` |

`build/dgun2573.nes` and `build/dgun2573a.nes` are NES 2.0 files (mapper 296,
console type VT32, 8 KiB PRG-RAM, 8 KiB CHR-RAM) for Furbtendulator.

## Running in Furbtendulator

The Linux port of Furbtendulator (`furb_cli`) crashes on VT32 images because
it never allocates the 16-bit CHR tables for that console type. Apply
`tools/furb/vt32-chr16.patch` to `src-mappers/src/Hardware/h_OneBus.cpp` and
rebuild. Then:

```bash
FURB_CLI=/path/to/furb_cli python3 tools/bootgame.py build/dgun2573.bin 223 shots/
```

This boots record 223 (*Dark Castle*, one of the hidden games) through the
real menu launcher and saves PNG frames.

## How the firmware works (short version)

* The menu runs from the last 16 KiB of ROM bank `$70000`. Its opcodes are
  XORed with `$A1` (VT32 opcode encryption, `$411E`). Only the first 20
  bytes of the reset handler are plain.
* A 12-byte **launch record** per game gives the PRG and CHR offsets, sizes
  and mapper mode. A copy of the launcher in RAM (`$0408`) programs the VT32
  banking registers, turns encryption off and jumps to the game's reset
  vector. See [docs/unused.md](docs/unused.md) and the comments in
  `src/menu/code.s`.
* The game list, the names and the records are tables in `src/menu/data.s`.

## License

The repository is released under [CC0 1.0](LICENSE), **except for the images**.
The pictures in `wiki/images/` are screenshots and graphics from the
copyrighted games and menu on the device. They are included under fair use, to
document and illustrate the firmware, and are not covered by CC0.

## Credits

* The dumps and the hardware notes come from MAME (`nes_vt32.cpp`, driver by
  David Haywood).
* [Furbtendulator](https://github.com/FurblandChannel/Furbtendulator) is a fork
  of NintendulatorNRS; `furb` / `furb_cli` is its Linux port.
