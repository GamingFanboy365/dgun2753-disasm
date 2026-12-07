; dreamGEAR My Arcade Gamer V Portable (DGUN-2573), set 2 (MAME dgun2573a, older)
; Menu bank: ROM $70000-$7FFFF (64 KiB).  Assemble with tools/asm6502.py.

.include "data.s"       ; $70000-$7BFFF  tables, names, launch records, graphics
.include "code.s"       ; $7C000-$7FFFF  menu program (opcode-encrypted)
