#!/usr/bin/env python3
"""Find never-executed menu code between traced code (writes tools/menu_static_SET.txt).

A gap is accepted as code if it starts right after RTS/RTI/JMP, decodes with the
$A1 opcode XOR into valid instructions up to an RTS/RTI/JMP, contains no BRK,
and every branch/JSR/JMP target it names lies in the code half or in RAM.
Repeats until no new code is found.

Usage: scan_static.py ROM TARGET
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen_menu_asm as g  # noqa: E402
from dis6502 import decode  # noqa: E402


def main():
    rom = open(sys.argv[1], 'rb').read()
    tag = sys.argv[2]
    g.configure(tag)
    img = g.Image(rom)
    vb = g.ROM_BASE + g.SIZE - 6
    vec = [rom[vb + 2 * k] | rom[vb + 1 + 2 * k] << 8 for k in range(3)]
    img.trace([img.rom_of(v) for v in vec])
    for line in open(os.path.join(HERE, 'entries', tag + '.txt')):
        line = line.split('#')[0].strip()
        if line:
            r = img.rom_of(int(line, 16))
            if r is not None:
                img.trace([r])
    found = []
    changed = True
    while changed:
        changed = False
        i = 1
        while i < g.SIZE:
            if img.kind[i] is None and img.kind[i - 1] is not None:
                # previous instruction must be a stop instruction
                k = i - 1
                while img.kind[k] == 'arg':
                    k -= 1
                prev = img.ins.get(g.ROM_BASE + k)
                if prev and prev[1] in ('RTS', 'RTI', 'JMP'):
                    rofs = g.ROM_BASE + i
                    pc = img.logical(rofs)
                    j, ok, count = rofs, False, 0
                    while j < g.ROM_BASE + g.SIZE and img.kind[j - g.ROM_BASE] is None:
                        n, mn, mode, v, t = decode(rom[j:j + 3], 0, img.logical(j), img.xor_at(j))
                        if mn is None or mn == 'BRK':
                            break
                        if mode == 'rel' or (mn in ('JSR', 'JMP') and mode == 'abs'):
                            if not (v >= g.CPU_BASE or v < 0x0800 or 0x6000 <= v < 0x8000):
                                break
                        count += 1
                        j += n
                        if mn in ('RTS', 'RTI', 'JMP'):
                            ok = count >= 1
                            break
                    if ok:
                        trial = g.Image(rom)
                        trial.kind, trial.ins, trial.quiet = list(img.kind), dict(img.ins), True
                        ok = trial.trace([rofs])
                    if ok:
                        img.trace([rofs])
                        found.append(pc)
                        changed = True
            i += 1
    out = os.path.join(HERE, 'static', tag + '.txt')
    with open(out, 'w') as f:
        f.write('# Code never seen executing in emulator traces, found by tools/scan_static.py:\n'
                '# each gap starts right after RTS/RTI/JMP and decodes cleanly with the $A1\n'
                '# opcode XOR up to a terminating instruction.  See docs/unused.md.\n')
        for pc in sorted(found):
            f.write('%04X\n' % pc)
    print('%d static entry points -> %s' % (len(found), out))


if __name__ == '__main__':
    main()
