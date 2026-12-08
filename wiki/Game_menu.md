<table align="right"><tr><td align="center"><img src="images/Menu_page1.png" width="256" alt="Page 1 of the menu"><br><sub>Page 1 of the menu</sub></td></tr></table>

<table align="right"><tr><td align="center"><img src="images/Menu_page2.png" width="256" alt="Page 2, after pressing Right"><br><sub>Page 2, after pressing Right</sub></td></tr></table>

The **game menu** is the program that starts when the [My Arcade Gamer V Portable](My_Arcade_Gamer_V_Portable.md) is switched
on. It lists the 220 games and starts the one the player chooses.

## Using the menu
- The screen shows "220 IN 1", a preview picture of the selected game, and eight game names.
- **Up** and **Down** move the cursor; **Left** and **Right** turn the page.
- **Start** launches the selected game. (A does not.)
- Holding **A + B + Start** opens the hidden [factory test mode](Factory_test_mode.md).

A cartoon monkey in a jungle scene fills the bottom left of the screen. In the
[Furbtendulator](Furbtendulator.md) emulator the background is magenta; this has not been checked on real
hardware.

## Where it lives
The menu occupies ROM `$70000-$7FFFF`:
- `$70000-$7BFFF`: six 8 KiB data banks (`$38-$3D`), mapped at CPU `$8000` through register `$4107`. They hold the screen descriptions, the game lists, the game names, the [launch records](Launch_record.md), the preview pictures and the product settings.
- `$7C000-$7FFFF`: the 16 KiB program, fixed at CPU `$C000-$FFFF`. Almost all of it is protected by [opcode encryption](Opcode_encryption.md).
The menu's tile graphics are read from the bottom of the flash (`$0000000-$006FFFF`). See [ROM map](ROM_map.md).

## How it works
### Start-up
The reset handler (`$F291`) turns on opcode encryption, clears RAM, sets up the VT32's video
registers and the LCD controller (over `$4140-$4142`), silences the sound and copies a small
routine to `$6100` that the NMI handler calls every frame (it reads the volume buttons).

### State machine
The main loop calls the handler for the current state through a table at `$D6CF`. The state is a
mode (`$0060`, always 0) and a sub-state (`$0061`). Only sub-state 0, the game menu, is ever used;
sub-states 1-4 are unused screens, among them a product picker (see [Unused content](Unused_content.md)).

### Game lists
The list to show depends on the product index (`$0111`). Index 0 is the 220-in-1 list; indexes 1-5
are the [single-game product configurations](Single-game_product_configurations.md), which are never selected. Each list entry is four
bytes: a pointer to the game's name, the launch record number and a zero. The main list has 226
entries but the game count is 220, so the last six are [hidden games](Hidden_games.md).

Each product's settings give two numbers: how many entries the menu claims to have, and how many
of them are real. Each entry is numbered on screen ("1.", "2.", …, up to nine digits). Entries
past the real limit are filled with a random game from the list that is not already on the page.
For the 220-in-1 menu both numbers are 220, so this never happens. The single-game products
claim 888,888 or 999,999 entries with one real game (see
[Game counts](Single-game_product_configurations.md#game-counts)).

### Preview pictures
The preview picture comes from a table at `$EAC5` in the menu program with 8 bytes for each of the
248 [launch records](Launch_record.md), so it follows the record number, not the list position. The table has a
picture for every record, including the 28 games the menu never shows (see
[Unused content#Unused preview pictures](Unused_content.md#unused-preview-pictures)).

### Sound
The menu has no tune in the usual NES sense: its music and its cursor sound are 8-bit recordings
played on two of the [VT32](VT32.md)'s PCM channels. A three-entry table at `$D6B7` gives where
each recording starts in the flash, in 64-byte units:

| Entry | ROM | Length (bytes) | Use |
|---:|---|---:|---|
| 0 | `$1950000` | 481,599 | never played; sounds like "The Fox (What Does the Fox Say?)" ([unused](Unused_content.md#unused-sound-sample)) |
| 1 | `$19C5A00` | 2,052 | cursor sound, channel A |
| 2 | `$1880000` | 847,334 | menu music (a jungle-style tune), channel B, restarted whenever it ends |

The PCM registers (`$4012`, `$4032-$4038`) are not described in public documentation; the NESdev
Wiki's VT02+ sound page covers only `$4030`, `$4031` and `$4035`.[^vt02snd] What they do here was worked out
from the menu code. [Furbtendulator](Furbtendulator.md) does not play these channels, so the menu is silent in it.

### Starting a game
When Start is pressed, the menu fades out, stops the sound, clears RAM and video memory, and copies
the selected game's 12-byte [launch record](Launch_record.md) to `$0400`. It then copies the game launcher to `$0408`
and jumps to it. The launcher programs the VT32's PRG and CHR banking registers from the record,
turns opcode encryption off and jumps through the game's reset vector.

## Source
The disassembly is in `src/menu/` (set 1) and `src/menu_set2/` (set 2).
`build.py` reassembles it into a flash image identical to the original dump.

---
*Categories: Firmware*

[^vt02snd]: [VT02+ Sound](https://www.nesdev.org/wiki/VT02%2B_Sound), NESdev Wiki.
