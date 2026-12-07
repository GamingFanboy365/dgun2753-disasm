The [VT32](VT32.md) can **encrypt opcodes**: when register `$411E` is non-zero, every opcode byte the CPU
fetches is XORed with `$A1`. Operand bytes and data are not changed. The [game menu](Game_menu.md) of the
[My Arcade Gamer V Portable](My_Arcade_Gamer_V_Portable.md) uses this to hide its code.

## How the menu uses it
- The reset handler (`$F291`) starts in plain code. Its first 20 bytes (`$F291-$F2A4`) set up the stack, write `$411E` and jump; the change takes effect after that jump.
- From `$F2AB` on, every opcode of the 16 KiB menu program is stored XORed with `$A1`.
- Routines that the menu copies to RAM are encrypted too: the game launcher (copied to `$0408`) and the NMI hook (copied to `$6100`) both run while encryption is still on.
- The game launcher writes 0 to `$411E` just before it jumps to a game, so the games themselves run unencrypted.
- The [factory test mode](Factory_test_mode.md) program is not encrypted; the menu turns encryption off before it jumps there.

## In the disassembly
`src/menu/code.s` is written as plain 6502 source. The line `.xor $A1` tells
the assembler to XOR opcodes as it writes them, and `.xor 0` turns that off for the
plaintext prologue. The disassembler (`tools/dis6502.py --xor A1`) does the reverse.

---
*Categories: Hardware, Firmware*
