**Furbtendulator** is an emulator for NES-compatible hardware, including the VT "OneBus" chips
such as the [VT32](VT32.md). It is a fork of NintendulatorNRS.[^furb]
This project used its Linux port, `furb_cli`, which runs a ROM headlessly with scripted
input and writes frames, traces and RAM dumps.

## Running the My Arcade Gamer V Portable
Two things are needed:
- **A header.** The raw flash dump is wrapped as an NES 2.0 file: mapper 296, console type VT32 (`$09`), 8 KiB PRG-RAM (the menu runs a routine from `$6100`) and 8 KiB CHR-RAM. `build.py` writes these files; `tools/mkhdr.py` does it for any dump.
- **A fix.** Without it, `furb_cli` crashes as soon as the screen is drawn: the OneBus code only allocates its 16-bit CHR tables for the VT09 and VT369 console types. The repository's `tools/furb/vt32-chr16.patch` adds the VT32 to both checks in `h_OneBus.cpp`.

With both, the menu, the [factory test mode](Factory_test_mode.md) and all games with data run. The menu background
shows as magenta; this has not been compared with real hardware.

## How it was used
- **Coverage**: `--trace` output, de-duplicated, gave the list of every instruction the menu runs, which seeded the disassembler.
- **Hidden games**: `tools/bootgame.py` boots any [launch record](Launch_record.md) and saves screenshots; all 248 were run this way.
- **Unused states**: RAM was patched to force the menu into its unused screens.

---
*Categories: Tools*

[^furb]: [Furbtendulator](https://github.com/FurblandChannel/Furbtendulator) on GitHub; see also the README of the `furb` Linux port.
