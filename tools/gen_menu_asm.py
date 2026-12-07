#!/usr/bin/env python3
"""Generate the menu firmware disassembly (src/menu/code.s) from a ROM.

The menu's code lives in the last 16 KiB of the menu bank (ROM $7C000-$7FFFF,
CPU $C000-$FFFF).  Every opcode except the reset prologue is XOR-$A1
encrypted (VT32 $411E).  Two blocks are copied to RAM before they run and are
emitted with .base so they assemble at their run-time address.

Code is found by recursive descent from the vectors plus a list of extra entry
points (tools/menu_entries.txt, collected from emulator traces and by hand).
Names and comments come from tools/menu_labels.txt:

    ADDR NAME [; comment]        label at a code/data address
    ADDR =NAME [; comment]       name for a RAM/register address (constant)
    ADDR ;comment                comment only

Usage: gen_menu_asm.py ROM OUT.s TARGET      (TARGET: menu_set1, menu_set2, test)
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from dis6502 import decode  # noqa: E402

# Disassembly targets.  rom: file offset of cpu; plain: CPU range that runs
# unencrypted; reloc: (rom_start, length, run_address) blocks copied to RAM.
TARGETS = {
    'menu_set1': dict(rom=0x7C000, cpu=0xC000, size=0x4000, xor=0xA1, plain=(0xF291, 0xF2A5),
                      reloc=[(0x7E4EA, 0xFB, 0x0408),    # game launcher, copied by LaunchGame
                             (0x7F629, 0x4B, 0x6100),    # NMI hook, copied by CopyNmiHook
                             (0x7FF00, 0x4B, 0x6100)],   # alternate NMI hook (unused copy)
                      title='menu firmware, code half (set 1, dgun2573)'),
    'menu_set2': dict(rom=0x7C000, cpu=0xC000, size=0x4000, xor=0xA1, plain=(0xF291, 0xF2A5),
                      reloc=[(0x7E4EA, 0xFB, 0x0408), (0x7F629, 0x4B, 0x6100), (0x7FF00, 0x4B, 0x6100)],
                      title='menu firmware, code half (set 2, dgun2573a)'),
    'test': dict(rom=0x1FFC000, cpu=0xC000, size=0x4000, xor=0x00, plain=(0, 0), reloc=[],
                 title='hidden factory test program (A+B+Start on the menu)'),
}
ROM_BASE = CPU_BASE = SIZE = XOR = 0
PLAIN = (0, 0)
RELOC = []


def configure(target):
    global ROM_BASE, CPU_BASE, SIZE, XOR, PLAIN, RELOC
    t = TARGETS[target]
    ROM_BASE, CPU_BASE, SIZE, XOR, PLAIN, RELOC = t['rom'], t['cpu'], t['size'], t['xor'], t['plain'], t['reloc']
    return t

BRANCH = {'BPL', 'BMI', 'BVC', 'BVS', 'BCC', 'BCS', 'BNE', 'BEQ'}
STOP = {'RTS', 'RTI', 'JMP', 'BRK'}
UNDOC_NOP = {0x1A, 0x3A, 0x5A, 0x7A, 0xDA, 0xFA}  # 1-byte undocumented NOPs


def load_labels(path):
    labels, consts, comments = {}, {}, {}
    if not os.path.exists(path):
        return labels, consts, comments
    for line in open(path, encoding='utf-8'):
        line = line.rstrip('\n')
        if not line.strip() or line.lstrip().startswith('#'):
            continue
        m = re.match(r'\s*\$?([0-9A-Fa-f]+)\s*(=?)([A-Za-z_]\w*)?\s*(?:;\s?(.*))?$', line)
        if not m:
            raise SystemExit('bad label line: ' + line)
        a = int(m.group(1), 16)
        if m.group(3):
            (consts if m.group(2) else labels)[a] = m.group(3)
        if m.group(4):
            comments[a] = m.group(4)
    return labels, consts, comments


class Image:
    """The 16 KiB code half of the menu bank, with relocation-aware addressing."""

    def __init__(self, rom):
        self.rom = rom
        self.kind = [None] * SIZE      # None=data, 'op', 'arg'
        self.ins = {}                  # rom offset -> (len, mn, mode, value, text, logical)
        self.quiet = False

    def segment_of(self, rofs):
        for start, ln, run in RELOC:
            if start <= rofs < start + ln:
                return start, run
        return ROM_BASE, CPU_BASE

    def logical(self, rofs):
        start, run = self.segment_of(rofs)
        return run + rofs - start

    def rom_of(self, addr, prefer=None):
        """CPU address -> ROM offset (or None if outside the image)."""
        if prefer is not None:
            start, ln, run = prefer
            if run <= addr < run + ln:
                return start + addr - run
        for start, ln, run in RELOC:
            if run <= addr < run + ln and prefer is None:
                return start + addr - run
        if CPU_BASE <= addr < CPU_BASE + SIZE:
            return ROM_BASE + addr - CPU_BASE
        return None

    def xor_at(self, rofs):
        a = rofs - ROM_BASE + CPU_BASE
        return 0 if PLAIN[0] <= a < PLAIN[1] else XOR

    def trace(self, seeds):
        """Recursive descent.  Returns False if it ran into an invalid opcode."""
        good = True
        work = list(seeds)
        while work:
            rofs = work.pop()
            while rofs is not None and ROM_BASE <= rofs < ROM_BASE + SIZE:
                i = rofs - ROM_BASE
                if self.kind[i] == 'op':
                    break
                if self.kind[i] == 'arg':
                    print('warning: overlapping code at $%05X' % rofs, file=sys.stderr)
                    break
                pc = self.logical(rofs)
                buf = self.rom[rofs:rofs + 3]
                n, mn, mode, v, text = decode(buf, 0, pc, self.xor_at(rofs))
                if mn is None and (buf[0] ^ self.xor_at(rofs)) in UNDOC_NOP:
                    n, mn, mode, v, text = 1, 'NOP*', 'imp', None, 'NOP*'
                if mn is None or mn == 'BRK':
                    if not self.quiet:
                        print('warning: bad opcode at $%04X (rom $%05X)' % (pc, rofs), file=sys.stderr)
                    good = False
                    break
                self.kind[i] = 'op'
                for k in range(1, n):
                    self.kind[i + k] = 'arg'
                self.ins[rofs] = (n, mn, mode, v, text, pc)
                seg = self.segment_of(rofs)
                segrel = None
                for s in RELOC:
                    if s[0] == seg[0]:
                        segrel = s
                if mn in BRANCH or (mn in ('JSR', 'JMP') and mode == 'abs'):
                    t = self.rom_of(v, segrel)
                    if t is not None:
                        work.append(t)
                if mn in STOP:
                    break
                rofs += n
        return good


def main():
    args = sys.argv[1:]
    rom = open(args[0], 'rb').read()
    out = args[1]
    tag = args[2]
    tinfo = configure(tag)
    labels, consts, comments = load_labels(os.path.join(HERE, 'labels', tag + '.txt'))
    common = os.path.join(HERE, 'labels', 'hardware.txt')
    if os.path.exists(common):
        _l, c2, k2 = load_labels(common)
        for a, n in c2.items():
            consts.setdefault(a, n)
        for a, c in k2.items():
            comments.setdefault(a, c)
    img = Image(rom)
    seeds = []
    vbase = ROM_BASE + SIZE - 6
    vec = [rom[vbase + 2 * k] | rom[vbase + 1 + 2 * k] << 8 for k in range(3)]
    for v in vec:
        seeds.append(img.rom_of(v))
    img.trace(seeds)
    seeds = []
    for fn in ('entries', 'static', 'manual'):
      entries = os.path.join(HERE, fn, tag + '.txt')
      if os.path.exists(entries):
        for line in open(entries):
            line = line.split('#')[0].strip()
            if line:
                a = int(line, 16)
                r = img.rom_of(a)
                if r is not None:
                    seeds.append(r)
    for r in seeds:          # ascending, so true instruction starts win
        img.trace([r])

    # ---- label assignment
    names = {}          # logical address -> name (code/data inside the image)
    for rofs, (n, mn, mode, v, text, pc) in img.ins.items():
        if v is None or mode in ('imm',):
            continue
        if mn in BRANCH or mn in ('JSR', 'JMP') and mode == 'abs':
            prefix = 'sub' if mn == 'JSR' else 'loc'
            seg = [s for s in RELOC if s[0] == img.segment_of(rofs)[0]]
            t = img.rom_of(v, seg[0] if seg else None)
            if t is not None and img.kind[t - ROM_BASE] == 'op':
                cur = names.get((t, v))
                if cur is None or (prefix == 'sub' and cur.startswith('loc')):
                    names[(t, v)] = '%s_%04X' % (prefix, v)
        elif mode in ('abs', 'abx', 'aby', 'ind') and v >= CPU_BASE:
            t = img.rom_of(v)
            if t is not None and (t, v) not in names:
                if img.kind[t - ROM_BASE] is None:
                    names[(t, v)] = 'tbl_%04X' % v
                elif img.kind[t - ROM_BASE] == 'op':
                    names[(t, v)] = 'loc_%04X' % v
    for v in vec:
        t = img.rom_of(v)
        names.setdefault((t, v), 'vec_%04X' % v)
    # user names override
    by_rom = {}
    for (t, v), nm in names.items():
        nm = labels.get(v, nm)
        by_rom[t] = (v, nm)
    for a, nm in labels.items():
        t = img.rom_of(a)
        if t is not None and t not in by_rom:
            by_rom[t] = (a, nm)
    addr_name = {}
    for t, (v, nm) in by_rom.items():
        if img.kind[t - ROM_BASE] == 'arg':
            continue  # never label the middle of an instruction
        addr_name.setdefault(v, nm)

    # each relocated block also gets a label at its ROM (copy source) address
    reloc_src = {}
    for start, ln, run in RELOC:
        a = start - ROM_BASE + CPU_BASE
        reloc_src[a] = labels.get(a, 'src_%04X' % a)

    def sym(v, mode, rofs):
        """Render an operand value symbolically."""
        if v is None:
            return None
        if v >= CPU_BASE and mode in ('abs', 'abx', 'aby', 'ind'):
            r = ROM_BASE + v - CPU_BASE
            for start, ln, run in RELOC:
                if start <= r < start + ln:
                    a = start - ROM_BASE + CPU_BASE
                    return reloc_src[a] + ('+%d' % (v - a) if v != a else '')
        seg = [s for s in RELOC if s[0] == img.segment_of(rofs)[0]]
        if v in consts and v < CPU_BASE:
            return consts[v]
        t = img.rom_of(v, seg[0] if seg else None)
        if t is not None and t in by_rom and by_rom[t][0] == v and img.kind[t - ROM_BASE] != 'arg':
            return by_rom[t][1]
        if t is not None and v >= CPU_BASE:
            # inside the image but no label at that exact byte: label + offset
            for d in range(1, 4):
                tt = t - d
                if tt in by_rom and by_rom[tt][0] == v - d:
                    return '%s+%d' % (by_rom[tt][1], d)
        return None

    lines = []
    w = lines.append
    w('; ' + '=' * 76)
    w('; dreamGEAR My Arcade Gamer V Portable (DGUN-2573) - ' + tinfo['title'])
    w('; ROM $%X-$%X, CPU $%04X-$%04X.  Generated by tools/gen_menu_asm.py,' % (ROM_BASE, ROM_BASE + SIZE - 1, CPU_BASE, CPU_BASE + SIZE - 1))
    w('; names and comments from tools/labels/%s.txt and tools/labels/hardware.txt.' % tag)
    if XOR:
        w('; Opcodes are XOR-$%02X encrypted (VT32 $411E); .xor tells the assembler.' % XOR)
    w('; ' + '=' * 76)
    w('')
    w('.include "symbols.inc"')
    w('')
    cur_xor = None
    cur_base = None
    rofs = ROM_BASE
    end = ROM_BASE + SIZE
    data_run = []

    def flush_data():
        if not data_run:
            return
        start = data_run[0][0]
        row = []
        for k, (ro, b) in enumerate(data_run):
            row.append('$%02X' % b)
            if len(row) == 16 or k == len(data_run) - 1:
                w('    .byte ' + ', '.join(row))
                row = []
        data_run.clear()

    while rofs < end:
        seg_start, run = img.segment_of(rofs)
        logical = run + rofs - seg_start
        want_base = run - seg_start  # identifies segment
        if want_base != cur_base:
            flush_data()
            w('')
            if run != CPU_BASE:
                w('%s:%s; copy source, ROM address $%04X' % (reloc_src[rofs - ROM_BASE + CPU_BASE], ' ' * 8, rofs - ROM_BASE + CPU_BASE))
            w('.base $%04X%s' % (logical, '   ; copied to RAM before it runs' if run != CPU_BASE else ''))
            cur_base = want_base
        lab = addr_name.get(logical)
        if lab and img.kind[rofs - ROM_BASE] != 'arg':
            t = img.rom_of(logical, [s for s in RELOC if s[0] == seg_start][0] if run != CPU_BASE else None)
            if t == rofs:
                flush_data()
                w('')
                if logical in comments:
                    for c in comments[logical].split('\\n'):
                        w('; ' + c)
                w('%s:' % lab)
        if rofs in img.ins:
            flush_data()
            n, mn, mode, v, text, pc = img.ins[rofs]
            x = img.xor_at(rofs)
            if x != cur_xor:
                w('.xor $%02X' % x)
                cur_xor = x
            s = sym(v, mode, rofs) if mode not in ('imm',) else None
            if v is None:
                op = ''
            elif mode == 'imm':
                op = '#$%02X' % v
            elif s is None:
                if mode == 'rel':
                    op = '$%04X' % v
                elif mode in ('zp', 'zpx', 'zpy', 'izx', 'izy'):
                    op = '$%02X' % v
                else:
                    op = ('a:' if v < 0x100 and mode != 'ind' else '') + '$%04X' % v
            else:
                op = ('a:' if v < 0x100 and mode in ('abs', 'abx', 'aby') else '') + s
            fmt = {'imp': '{m}', 'acc': '{m} A', 'imm': '{m} {o}', 'zp': '{m} {o}', 'zpx': '{m} {o},X',
                   'zpy': '{m} {o},Y', 'izx': '{m} ({o},X)', 'izy': '{m} ({o}),Y', 'rel': '{m} {o}',
                   'abs': '{m} {o}', 'abx': '{m} {o},X', 'aby': '{m} {o},Y', 'ind': '{m} ({o})'}[mode]
            txt = '    ' + fmt.format(m=mn, o=op)
            if mn == 'NOP*' or (mn and mn.startswith('.')):
                txt = '    .byte $%02X%s; undocumented 1-byte NOP' % (rom[rofs], ' ' * 22)
            com = comments.get(pc) if not (lab and pc == logical) else None
            if com and not lab:
                txt = '%-40s; %s' % (txt, com)
            elif pc in comments and pc != logical:
                txt = '%-40s; %s' % (txt, comments[pc])
            w('%-40s; $%04X' % (txt, pc) if ';' not in txt else txt)
            rofs += n
        else:
            data_run.append((rofs, rom[rofs]))
            rofs += 1
    flush_data()
    w('')
    with open(out, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines))
    inc = os.path.join(os.path.dirname(out), 'symbols.inc')
    with open(inc, 'w', encoding='utf-8') as f:
        f.write('; RAM variables and hardware registers used by the menu.\n')
        f.write('; Generated from tools/labels/%s.txt by gen_menu_asm.py.\n\n' % tag)
        for a in sorted(consts):
            c = comments.get(a, '') if a < 0x6000 or a >= 0x2000 else ''
            f.write('%-24s = $%04X%s\n' % (consts[a], a, ('    ; ' + comments[a]) if a in comments and a not in addr_name else ''))
    ncode = sum(1 for k in img.kind if k)
    print('%s: %d code bytes, %d data bytes, %d labels' % (out, ncode, SIZE - ncode, len(addr_name)))


if __name__ == '__main__':
    main()
