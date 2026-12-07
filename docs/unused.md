# Unused and hidden content

Everything below was found in the disassembly and then checked in the
emulator (Furbtendulator with `tools/furb/vt32-chr16.patch`). Unless stated
otherwise, it applies to both dumps (set 1 `dgun2573`, set 2 `dgun2573a`).
Record numbers are indexes into `LaunchRecordPtrs` (`src/menu/data.s`).
To boot any record yourself, use `tools/bootgame.py ROM N OUTDIR`.

## Games

The menu has 248 launch records and 248 names (one name per record), but the
main list shows 220. The rest break down as follows.

### Hidden entries at the end of the main list (6, all playable)

The main list (`GameList_Main`, ROM `$702D8`) has 226 entries, but the
game count at ROM `$7023B` is `$DC` (220). The menu never scrolls past
entry 220, so the last six are unreachable:

| Rec | Name | PRG offset | Size | Boots? |
|----:|------|-----------:|-----:|--------|
| 223 | DARK CASTLE    | `$0EB4000` | 16 KiB | yes, playable |
| 227 | FIRST DEFENDER | `$0EC8000` | 16 KiB | yes, playable |
| 233 | GOBLET TOWER   | `$0EE0000` | 16 KiB | yes, playable |
| 237 | LABYRINTH      | `$0EF0000` | 16 KiB | yes, playable |
| 239 | MAGIC BUBBLE   | `$0EF8000` | 16 KiB | yes, playable |
| 245 | SHREW MOUSE    | `$0F1C000` | 16 KiB | yes, title and option screens |

### Records that no list uses (17 playable)

These have a name, a launch record and complete game data, but no game list
points at them:

| Rec | Name | PRG offset | Size |
|----:|------|-----------:|-----:|
| 14  | HARD MISSION   | `$11E0000` | 64 KiB |
| 22  | AVIATOR        | `$1380000` | 32 KiB |
| 30  | CRAPS          | `$13E0000` | 32 KiB |
| 66  | PUZZLE BLOCKS  | `$15B0000` | 32 KiB |
| 70  | ROULETTE       | `$15E0000` | 32 KiB |
| 76  | SUDOKU         | `$1618000` | 32 KiB |
| 86  | BUBBLES        | `$1760000` | 16 KiB |
| 98  | ICARIAN        | `$179C000` | 16 KiB |
| 103 | OLDMAID        | `$17B8000` | 16 KiB |
| 123 | SUNKEN SHIP    | `$08C0000` | 256 KiB |
| 125 | THE HACKER     | `$0980000` | 256 KiB |
| 129 | MAHJONG        | `$0A80000` | 128 KiB |
| 133 | VANGVARD (title screen reads "VANGUARD") | `$0B20000` | 128 KiB |
| 144 | BLOCKS WORLD   | `$0C28000` | 32 KiB |
| 152 | CRAZY EIGHTES (sic) | `$0C68000` | 32 KiB |
| 160 | FALLING BLOCKS | `$0CB0000` | 32 KiB |
| 176 | JUMPING KID    | `$0D38000` | 32 KiB |

Record 176 *Jumping Kid* is not the same program as the listed record 49 of
the same name. Both show an "Amusement Park Jumping Kid" title, but they have
different title art and different first stages, and only 20% of their bytes
match. Record 133 *Vangvard* is another build of the listed record 7
*Vanguard*, a top-down tank game. 74% of their 128 KiB PRG is identical.
Record 7 has a painted title screen; record 133 has a simpler title with a
1 PLAYER / 2 PLAYERS menu.

### Records that point at erased flash (5, missing)

Records 0-4 describe 512 KiB games at `$380000-$5FFFFF`, but that whole
2.5 MiB area is erased (`$FF`) in both dumps. Launching them gives a black
screen. The games were never programmed:

| Rec | Name | Used by |
|----:|------|---------|
| 0 | PICK APPLES     | single-game product 4 |
| 1 | SKETCHPAD       | single-game product 3 |
| 2 | GOT ON          | nothing |
| 3 | MERRY CHRISTMAS | nothing (the listed *Merry Christmas* is record 55) |
| 4 | FROG HOME       | single-game product 5 |

All five records use PRG size 0 (512 KiB), mapper mode `$411D` = 0 and
mirroring byte `$10`. That combination appears nowhere else, so these were
probably native VT32 titles, unlike the NES-format games used elsewhere.

### Duplicate names on the visible menu

* **FISHING** appears twice in the 220-game list. Record 12 is a fishing game
  with a "select the position" map. Record 119 is a different game with
  "Freedom" and "King Fish" modes and a pond/lake/gulf menu.

## Menu firmware

### Single-game product configurations

`ProductListTable` (ROM `$70202`) has six game lists: list 0 is the
220-in-1 menu, and lists 1-5 each hold one game (*Cut Fruit*,
*Jan Ken Punch*, *Sketchpad*, *Pick Apples*, *Frog Home*). Each has its own
menu screen (screens 5-9) and a 128-byte settings block in bank `$3A`
(`LoadProductConfig`, `$D9C7`). `ProductIndex` (`$0111`) is cleared at reset
and never set, so only the 220-in-1 configuration is ever used. Forcing it to
1-5 gives an empty blue menu screen. Three of the five products would launch
one of the missing games above.

The settings blocks contain the product codes NCC308315, NCC309315 and
NCC505315.

### Unused menu states

The main loop dispatches on `Mode` (`$0060`) and `SubState` (`$0061`) through
`StateTables` (`$D6CF`). Only mode 0 exists, and only sub-state 0 (the game
menu) is ever entered:

| Sub-state | Handler | What it does |
|---|---|---|
| 0 | `State0_GameMenu` `$D71D` | the 220-game menu (used) |
| 1 | `State1_Unused` `$D7B8` | a four-item vertical menu (Up/Down/Start, result in `$0104`) |
| 2 | `State2_ProductSelect` `$D7E3` | a 3-column grid that sets `ProductIndex`: a product picker |
| 3 | `State3_Unused` `$D820` | another screen driven by `ProductIndex` |
| 4 | `State4_Empty` `$D879` | a lone `RTS` |

Forcing states 1-3 shows corrupted screens: their screen descriptors (0-3)
point at data that no longer matches.

The reset code checks `$4134` for `$55` (a warm-boot marker) and picks a
starting sub-state of 2 for a cold boot. It then overwrites that with 0,
so the product picker never appears.

### External cartridge boot (`$F554`)

`BootExternalCartridge` is never called. It reads the jumper bits on `$412D`;
if they read 5 or 6, it copies one of two stubs (`$F573`, `$F5BB`) to `$0700`.
The stubs set `$412C` = 3 (PRG address bits above 32 MiB) and `$4100` = `$08`
or `$8C`, then jump through the new reset vector. This would boot from a
second flash chip or an external cartridge port.

### Other code

* `CopyGameNmiHook` (`$F603`): copies a 75-byte routine from `$FF00` to
  `$6100`. No code calls it; the menu only uses `CopyNmiHook` (`$F611`).
* The plaintext reset prologue contains undocumented NOP opcodes before
  encryption is enabled.

## Hidden factory test program

The last 16 KiB of the flash (`$1FFC000-$1FFFFFF`, `src/test/`) is a
separate program, unencrypted, with its own vectors. On the game menu, hold
**A + B + Start** (Pad1 must equal exactly `$D0`); `CheckTestModeCombo`
(`$D9ED`) copies `TestModeStub` to `$0300` and jumps to it.

The test screen shows a controller diagram for player 1 and player 2 and
lights each button as it is pressed. It also tests the volume buttons V+/V-
and prints `CHECKSUM 01234567`, which never changes.

## Differences between the two dumps

* The menu's hardware and LCD set-up code (`$C001-$C3B4`) differs.
* Short 6-byte runs in otherwise empty space differ, probably a build stamp.
* Several game areas differ, including a 16,852-byte run at `$0DE23CD`.
  MAME notes that some of set 2's menu graphics were not updated to the
  "Panda" theme used by the sports games in set 1.
