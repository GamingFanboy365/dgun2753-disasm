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

### Preview pictures for the games the menu never shows

`UpdatePreviewPicture` (`$E823`) picks the 64x64 preview from an 8-byte
table at `$EAC5` (ROM `$7EAC5`), indexed by **record number**, not by list
position. Each entry holds two data pointers, the picture number (= record
number), a bank (`$04` or `$05`) and `$01`. All 248 entries are present and
distinct, so all 28 games above have previews that are never displayed.

To view them, point the first 28 entries of the main list (ROM `$702D8`, 4
bytes each: name pointer, record, 0) at those records and move the cursor
down the list. The pictures are `wiki/images/Preview_NNN.png`. Those of the
five missing games (records 0-4) are the only data those games left on the
flash:

* *Pick Apples*: a red dinosaur carrying a tray, next to a bush.
* *Sketchpad*: framed pictures, one of them a mushroom house.
* *Got On*: four numbered panels, 1-4.
* *Merry Christmas* (record 3): the red dinosaur holding a gift box.
* *Frog Home*: a frog under a "6-1" sign.

### Duplicate names on the visible menu

* **FISHING** appears twice in the 220-game list. Record 12 is a fishing game
  with a "select the position" map. Record 119 is a different game with
  "Freedom" and "King Fish" modes and a pond/lake/gulf menu.

## Menu firmware

### Single-game product configurations

`ProductListTable` (ROM `$70202`) has six game lists: list 0 is the
220-in-1 menu, and lists 1-5 each hold one game (*Cut Fruit*,
*Jan Ken Punch*, *Sketchpad*, *Pick Apples*, *Frog Home*). Each has its own
menu screen (screens 5-9) and its own 128-byte font map in bank `$3A`
(`LoadProductConfig`, `$D9C7`, copies it to `$03D8`: the top and bottom tile
of each character `$20-$5F`). `ProductIndex` (`$0111`) is cleared at reset
and never set, so only the 220-in-1 configuration is ever used. Forcing it to
1-5 gives an empty blue menu screen. Three of the five products would launch
one of the missing games above.

Each product also has a line of text that `DrawGameListPage` draws at
column 22, row 22 (`Product0_Text`... in `src/menu/data.s`). For the
220-in-1 menu it is a single space. Products 1 and 2 have `NCC308315`,
products 3 and 5 `NCC309315` and product 4 `NCC505315`, so the single-game
menus would show that code in the bottom corner.

Each product's 16-byte list descriptor (pointers at ROM `$7020E`) starts
with a 32-bit `ListTotal` (`$0354`), the number of entries the menu claims,
and ends with `RealGameLimit` (`$0362`):

| Product | ListTotal | RealGameLimit |
|---|---:|---:|
| 0 (220-in-1) | 220 | 220 |
| 1-4 | 888,888 (`$0D9038`) | 1 |
| 5 | 999,999 (`$0F423F`) | 1 |

Every entry is printed with its number (`FormatEntryNumber`, up to 9
digits). `AppendGameName` fills each entry at or past `RealGameLimit` with
`PickRandomGame`: a random list index that is not already on the page. The
single-game products would have shown an "888888 in 1" or "999999 in 1" list
repeating their one game. With a one-game list, `PickRandomGame` can never
succeed for the second row and loops forever, which is probably why forcing
these products gives an empty screen. Patching product 0's `ListTotal`
(ROM `$7022D`) to 888,888 shows the effect: Left on page 1 goes to the last
page, entries 888881-888888, each a random game
(`wiki/images/Menu_888888.png`).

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
point at data that no longer matches. States 2 and 3 also run
`UpdateSelectorScreen`, which animates blocks of background tiles. Its data
is still there: bank `$3B` (7,520 bytes) holds ten frames of a 32 x 22 tile
animation for the product picker, and bank `$3A` a 3 x 2 grid of highlight
cells, one per product. With state 2 forced on, the animation plays, but the
graphics it was drawn for are gone, so it shows only garbled tiles. See
[menu.md](menu.md#selector-animations-unused-states-2-and-3).

The reset code checks `$4134` for `$55` (a warm-boot marker) and picks a
starting sub-state of 2 for a cold boot. It then overwrites that with 0,
so the product picker never appears.

### External cartridge boot (`$F554`)

`BootExternalCartridge` is never called. It reads the jumper bits on `$412D`;
if they read 5 or 6, it copies one of two stubs (`$F573`, `$F5BB`) to `$0700`.
The stubs set `$412C` = 3 (PRG address bits above 32 MiB) and `$4100` = `$08`
or `$8C`, then jump through the new reset vector. This would boot from a
second flash chip or an external cartridge port.

### Unused PCM sample

`PcmSampleTable` (`$D6B7`) points at three PCM samples, but the menu only
plays entries 1 (the cursor sound) and 2 (the menu music); `MusicIndex`
(`$00CA`) is 0 only between reset and the start of the menu. Entry 0 is a
481,599-byte sample at ROM `$1950000-$19C593E`, about 57% as long as the menu
music, and loud throughout. Played back as 8-bit audio, it sounds like
"The Fox (What Does the Fox Say?)", the song Ylvis released in September
2013 (identified by ear; the menu music itself is a jungle-style tune). The
song may once have been the menu music: `MusicIndex` still starts at 0, the
index of this entry. The sample rate is not known, so the exact length in seconds is not known
either. The data is the same in both dumps. See
[menu.md](menu.md#sound-vt32-pcm).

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

The program has four states (`$0071`, handlers listed at `$E211`). Its reset
code always starts state 1, the pad test. The rest is unused:

* **A test menu (state 0, `State0TestMenu`, `$E235`).** It is titled "测试"
  ("test") and offers `JOYSTIC TEST` and `JOYSTIC+CHECKSUM`. Start or Select
  moves between them and Up confirms. To see it, change the `#$01` at ROM
  `$1FFEF02` to `#$00`.
* **A flash checksum.** If the menu's second option was chosen,
  `RunFlashChecksum` (`$E883`) copies `FlashChecksum` (`$E89A`) to `$0400`
  and runs it with the screen off. It adds up every byte of the first 8 MiB
  of the flash (`$0000000-$07FFFFF`) into a 32-bit sum at `$C0-$C3`. For set 1
  the sum is `$5D7D8FB3`, for set 2 `$5D884C5A`. A RAM snapshot taken during
  the run matches the running total of those bytes.
  * The routine that would show the sum, `ShowChecksumDigits` (`$E82B`),
    splits it into eight hex digits for sprite objects, but nothing calls it.
    That is why the screen only shows the placeholder `01234567`.
  * When it finishes, the checksum sets `$4100 = $33` and `$410B = $85`. The
    test program itself runs with `$4100 = $FF` and `$410B = $80`. In
    Furbtendulator the screen stays white after the checksum.
* **States 2 and 3** (`$E355`, `$E384`). Forced on, state 2 draws a garbled
  screen, and pressing Up there goes back to the test menu (`State2Input`).
  State 3 is a blank screen.
* `RequestExitOnPad0B` (`$E40A`), `MapPad1ToLampsAlt` (`$E469`, a second
  button-to-lamp mapping) and `BankCompareTest` (`$E513`, which copies a test
  that compares two PRG banks to RAM and hangs on a mismatch) have no
  callers.
* The code from `$E940` to about `$EDFF` never runs: the per-frame table at
  `$E92E` sends every state to an `RTS`, and nothing else calls into it. It
  holds input and hardware drivers that the test program does not use:
  * **A serial chip driver** (`SerialInit` `$EA63`, `SerialReadByte` `$EA7D`,
    `SerialSendWords` `$E975`). It bit-bangs `$412C`: bit 0 is the clock,
    bit 2 the select line, bit 3 data out and bit 5 data in. A read sends
    the command `$03` and a 16-bit address, then clocks in 8 bits; `$03` is
    the usual READ command of SPI serial EEPROMs and flash chips. The entry
    code at `$E940` reads a byte from address `$03C0`, copies buffer bytes
    to `$4118`, `$4121`, `$4123`, `$412A` and `$4120`
    (`LoadExtRegsFromBuffer`), and sends 16-bit words back. What those
    registers do on the VT32 is not known.
  * **A Family BASIC-style keyboard scan** (`ReadFamilyKeyboard`, `$EB54`):
    `$4016 = $05`, then `$04`/`$06` for each half-row, 4 bits from `$4017`
    bits 1-4, 10 rows, stored inverted in `$A8-$B1`. This is the scan
    sequence the NESdev Wiki documents for the Family BASIC Keyboard.
  * **A mouse driver** (`ReadMouse`, `$EB92`): reads a 24-bit report from
    `$4016` bit 0 into `$1C-$1E`, turns it into two buttons and signed x/y
    movement (`MouseDirectionDeltas`, `MouseSignedDeltas`), accelerates
    large movements (`MouseAcceleration`) and moves a two-sprite pointer
    (`MoveMouseCursor`).
  * **A pad-driven pointer** (`$ED46-$EDAE`) that moves a point at `$B2/$B3`
    by 4 pixels per frame, read with `ReadPadsExpansion` (`$EDDF`), which
    also reads Famicom expansion-port pads.

Two credits are hidden in the program. Neither is shown on screen:

* `$F0F0`: `Program : Zhang Yuan Shen` (ASCII).
* `$CF8F`: `音效制作：王超` (GB2312), "Sound effects: Wang Chao". It belongs to the
  sound driver. `SoundCreditCheck` (`$C82D`) adds up its 14 bytes when the
  driver starts. If the total is not `$25`, the driver jumps into the middle
  of its own code and crashes, so the credit cannot be edited out. The same
  string is in 81 of the games on the flash, and the check code is in 75
  places.

## Differences between the two dumps

* The menu's hardware and LCD set-up code (`$C001-$C3B4`) differs.
* Short 6-byte runs in otherwise empty space differ, probably a build stamp.
* Several game areas differ, including a 16,852-byte run at `$0DE23CD`.
  MAME notes that some of set 2's menu graphics were not updated to the
  "Panda" theme used by the sports games in set 1.
