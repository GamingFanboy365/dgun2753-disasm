<table align="right"><tr><td align="center"><img src="images/Test_mode.png" width="256" alt="The test screen"><br><sub>The test screen</sub></td></tr></table>

<table align="right"><tr><td align="center"><img src="images/Test_menu.png" width="256" alt="The unused test menu, shown by patching the program's start state"><br><sub>The unused test menu, shown by patching the program's start state</sub></td></tr></table>

The **factory test mode** is a hidden program on the [My Arcade Gamer V Portable](My_Arcade_Gamer_V_Portable.md) for testing
the controls. It is a separate 16 KiB program stored in the last 16 KiB of the flash
(`$1FFC000-$1FFFFFF`), with its own reset, NMI and IRQ vectors. Much of it is unused, including a
test menu and a flash checksum.

## Opening it
On the [game menu](Game_menu.md), press **A + B + Start** together. The menu checks for exactly that
combination (controller value `$D0`) every frame. When it sees it, it copies a short routine to
`$0300` that maps the last 16 KiB of the flash at `$C000`, turns [opcode encryption](Opcode_encryption.md) off and jumps
through the new reset vector.

## The test screen
The screen shows two controller diagrams, labelled P1 and P2. Each has a D-pad, four round
buttons, Start and Select. P1 also has the volume buttons V+ and V−. Each button lights up while
it is pressed.

At the top the screen reads "CHECKSUM 01234567". The number never changes: it is a placeholder
(see [below](#flash-checksum)).

## Unused content
The program has four states, numbered 0 to 3. Its reset code always starts state 1, the test
screen above. The other three are never used.

### Test menu
State 0 is a menu titled "测试" ("test") with two options, "JOYSTIC TEST" and
"JOYSTIC+CHECKSUM". Start or Select moves between them and Up confirms; both go to the test
screen. To see it, change the byte at ROM `$1FFEF02` from `$01` to `$00`, which makes the program start
in state 0.

### Flash checksum
If "JOYSTIC+CHECKSUM" is chosen, the program copies a routine to RAM at `$0400` and runs it with
the screen off. It adds up every byte of the first 8 MiB of the flash (`$0000000-$07FFFFF`) into a
32-bit number. The total is `$5D7D8FB3` for the newer dump (MAME `dgun2573`) and
`$5D884C5A` for the older one (`dgun2573a`).

The result is never shown:
- The routine that would turn the sum into eight hex digits (at `$E82B`) has no callers. That is why the screen only shows the placeholder "01234567".
- When the sum is done, the routine sets the banking registers to `$4100` = `$33` and `$410B` = `$85`. These are not the values the test program runs with (`$FF` and `$80`). In the [Furbtendulator](Furbtendulator.md) emulator the screen stays white after the checksum.

### Other states and routines
- State 2 draws a garbled screen; pressing Up there returns to the test menu. State 3 is a blank screen.
- A second button-to-lamp mapping with a different bit order, and a routine that requests an exit when the pad reads `$0B`, are never called.
- A routine at `$E513` copies a test to RAM that maps two PRG banks and compares them, hanging if they differ. Nothing calls it.
- The code from about `$E940` to `$EDFF` never runs (the per-frame table sends every state to an empty routine). It holds drivers the test program does not use:
  - a serial chip driver on register `$412C` (clock, select, data out and data in on separate bits) that sends the command `$03` with a 16-bit address, the READ command of SPI serial EEPROMs and flash chips, and copies what it reads to the VT32 registers `$4118`, `$4120`, `$4121`, `$4123` and `$412A`, whose purpose is unknown;
  - a keyboard scan that follows the Family BASIC Keyboard protocol documented on the NESdev Wiki;[^fbkb]
  - a mouse driver that reads a 24-bit report, with acceleration and a two-sprite pointer;
  - a pointer moved by the D-pad, read together with Famicom expansion-port pads.

## Credits
Two staff credits are stored in the program but never displayed:
- "Program : Zhang Yuan Shen", in ASCII at `$F0F0`.
- "音效制作：王超" ("Sound effects: Wang Chao"), in GB2312 at `$CF8F`.

The second belongs to the sound driver. When the driver starts, it adds up the 14 bytes of the
credit and checks that the total is `$25`. If it is not, the driver jumps into the middle of its
own code and the program crashes, so the credit cannot simply be removed. The same credit string
appears in 81 of the games on the flash (for example ''[Curly Monkey2](games/Curly_Monkey2.md)*, *[Vanguard](games/Vanguard.md)'' and
''[Sudoku](games/Sudoku.md)''), which suggests they use the same sound driver.

## Source
`src/test/code.s`. It is not encrypted. Names and comments are in
`tools/labels/test.txt`.

---
*Categories: Firmware, Unused content*

[^fbkb]: [Family BASIC Keyboard](https://www.nesdev.org/wiki/Family_BASIC_Keyboard), NESdev Wiki.
