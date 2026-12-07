#!/usr/bin/env python3
"""Two-pass 6502 assembler for the dgun2573 disassembly.

The syntax is a small subset of ca65 so the sources read familiarly:

    NAME = expr            constant
    label:                 global label (also starts a new scope for @locals)
    @loop:                 local label, scoped to the previous global label
    .base expr             set the logical program counter (no padding);
                           used for code that is copied to RAM before running
    .xor expr              XOR every following *opcode* byte with expr
                           (VT32 opcode encryption, $411E); .xor 0 turns it off
    .byte a, b, "text"     bytes / strings
    .word a, b             little-endian words
    .res n[, fill]         n bytes of fill (default $FF)
    .incbin "file"[, ofs[, len]]
    .include "file"
    .assert expr, "msg"    fail the build if expr is zero

Operands: #imm, zp, abs, zp/abs,X / ,Y, (zp,X), (zp),Y, (abs), A.
Prefix an operand with a: to force absolute addressing for a value < $100
(the original code does this in places), e.g.  LDA a:$00C0.
Expressions: + - * / % & | ^ << >> ~, parentheses, <x (low byte), >x
(high byte), $hex, %binary, decimal, 'c', label names.

Usage: asm6502.py SOURCE.s OUTPUT.bin [-D NAME=VALUE ...] [--listing FILE]
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dis6502 import OPS  # noqa: E402

# mnemonic -> {mode: opcode}
TABLE = {}
for _op, (_m, _mode) in OPS.items():
    TABLE.setdefault(_m, {})[_mode] = _op
SIZE = {'imp': 1, 'acc': 1, 'imm': 2, 'zp': 2, 'zpx': 2, 'zpy': 2, 'izx': 2,
        'izy': 2, 'rel': 2, 'abs': 3, 'abx': 3, 'aby': 3, 'ind': 3}
BRANCHES = {'BPL', 'BMI', 'BVC', 'BVS', 'BCC', 'BCS', 'BNE', 'BEQ'}


class AsmError(Exception):
    pass


TOKEN = re.compile(r"\s*(\$[0-9A-Fa-f]+|%[01]+|\d+|'.'|[@A-Za-z_][\w@.]*|<<|>>|[-+*/%&|^~()<>])")


class Assembler:
    def __init__(self, defines=None):
        self.symbols = dict(defines or {})
        self.pass_no = 0

    # ---------------------------------------------------------------- exprs
    def eval(self, text, scope):
        toks = []
        pos = 0
        text = text.strip()
        while pos < len(text):
            m = TOKEN.match(text, pos)
            if not m:
                raise AsmError('bad expression: %r' % text)
            toks.append(m.group(1))
            pos = m.end()
        self._toks, self._i, self._scope = toks, 0, scope
        v = self._expr(0)
        if self._i != len(toks):
            raise AsmError('trailing junk in expression: %r' % text)
        return v

    PREC = {'|': 1, '^': 2, '&': 3, '<<': 4, '>>': 4, '+': 5, '-': 5, '*': 6, '/': 6, '%': 6}

    def _expr(self, minp):
        lhs = self._unary()
        while self._i < len(self._toks):
            op = self._toks[self._i]
            p = self.PREC.get(op)
            if p is None or p < minp:
                break
            self._i += 1
            rhs = self._expr(p + 1)
            lhs = {'|': lambda a, b: a | b, '^': lambda a, b: a ^ b, '&': lambda a, b: a & b,
                   '<<': lambda a, b: a << b, '>>': lambda a, b: a >> b, '+': lambda a, b: a + b,
                   '-': lambda a, b: a - b, '*': lambda a, b: a * b, '/': lambda a, b: a // b,
                   '%': lambda a, b: a % b}[op](lhs, rhs)
        return lhs

    def _unary(self):
        t = self._toks[self._i]
        self._i += 1
        if t == '-':
            return -self._unary()
        if t == '~':
            return ~self._unary() & 0xFFFF
        if t == '<':
            return self._unary() & 0xFF
        if t == '>':
            return (self._unary() >> 8) & 0xFF
        if t == '(':
            v = self._expr(0)
            if self._toks[self._i] != ')':
                raise AsmError('missing )')
            self._i += 1
            return v
        if t[0] == '$':
            return int(t[1:], 16)
        if t[0] == '%':
            return int(t[1:], 2)
        if t[0].isdigit():
            return int(t)
        if t[0] == "'":
            return ord(t[1])
        name = self._scope + t if t[0] == '@' else t
        if name in self.symbols:
            return self.symbols[name]
        if self.pass_no == 1:
            return 0x10000  # not defined yet: assume a 16-bit (absolute) value
        raise AsmError('undefined symbol %s' % name)

    # ---------------------------------------------------------------- parsing
    def operand(self, mn, text, scope):
        t = text.strip()
        if t == '' or t.upper() == 'A':
            return ('imp' if 'imp' in TABLE[mn] else 'acc'), None
        if t[0] == '#':
            return 'imm', self.eval(t[1:], scope)
        force_abs = False
        if t[:2].lower() == 'a:':
            force_abs, t = True, t[2:].strip()
        m = re.fullmatch(r'\((.*),\s*[xX]\s*\)', t)
        if m:
            return 'izx', self.eval(m.group(1), scope)
        m = re.fullmatch(r'\((.*)\)\s*,\s*[yY]', t)
        if m:
            return 'izy', self.eval(m.group(1), scope)
        m = re.fullmatch(r'(.*?),\s*([xXyY])', t)
        if m:
            v = self.eval(m.group(1), scope)
            r = m.group(2).lower()
            zp = (not force_abs) and v < 0x100 and ('zp' + r) in TABLE[mn]
            return ('zp' + r if zp else 'ab' + r), v
        if t[0] == '(' and t[-1] == ')' and mn == 'JMP':
            return 'ind', self.eval(t[1:-1], scope)
        v = self.eval(t, scope)
        if mn in BRANCHES:
            return 'rel', v
        zp = (not force_abs) and v < 0x100 and 'zp' in TABLE[mn]
        return ('zp' if zp else 'abs'), v

    def run(self, path):
        for self.pass_no in (1, 2):
            self.out = bytearray()
            self.pc = 0
            self.xor = 0
            self.scope = ''
            self.listing = []
            self.do_file(path)
        return bytes(self.out)

    def define(self, name, value):
        if self.pass_no == 2 and self.symbols.get(name) != value:
            raise AsmError('symbol %s changed between passes (%s -> %s)' % (name, self.symbols.get(name), value))
        if self.pass_no == 1 and name in self.symbols and self.symbols[name] != value:
            raise AsmError('symbol %s defined twice' % name)
        self.symbols[name] = value

    def emit(self, data):
        self.out += bytes(data)
        self.pc += len(data)

    def do_file(self, path):
        base = os.path.dirname(path)
        with open(path, encoding='utf-8') as f:
            lines = f.read().split('\n')
        for n, raw in enumerate(lines, 1):
            try:
                self.do_line(raw, base)
            except AsmError as e:
                raise AsmError('%s:%d: %s\n    %s' % (path, n, e, raw.strip()))

    @staticmethod
    def strip_comment(s):
        out, q = [], None
        for ch in s:
            if q:
                out.append(ch)
                if ch == q:
                    q = None
            elif ch in '"\'':
                q = ch
                out.append(ch)
            elif ch == ';':
                break
            else:
                out.append(ch)
        return ''.join(out).rstrip()

    @staticmethod
    def split_args(s):
        parts, cur, q, depth = [], [], None, 0
        for ch in s:
            if q:
                cur.append(ch)
                if ch == q:
                    q = None
                continue
            if ch == '"':
                q = ch
            elif ch == '(':
                depth += 1
            elif ch == ')':
                depth -= 1
            if ch == ',' and depth == 0:
                parts.append(''.join(cur).strip())
                cur = []
            else:
                cur.append(ch)
        if cur or parts:
            parts.append(''.join(cur).strip())
        return parts

    def do_line(self, raw, base):
        line = self.strip_comment(raw)
        if not line.strip():
            return
        m = re.match(r'\s*([A-Za-z_][\w]*)\s*=\s*(.+)$', line)
        if m:
            self.define(m.group(1), self.eval(m.group(2), self.scope))
            return
        m = re.match(r'\s*(@?[A-Za-z_][\w]*):\s*(.*)$', line)
        if m:
            name = m.group(1)
            if name[0] == '@':
                name = self.scope + name
            else:
                self.scope = name
            self.define(name, self.pc)
            line = m.group(2)
            if not line.strip():
                return
        parts = line.strip().split(None, 1)
        word = parts[0]
        rest = parts[1] if len(parts) > 1 else ''
        lw = word.lower()
        start = len(self.out)
        if lw == '.base':
            self.pc = self.eval(rest, self.scope)
        elif lw == '.xor':
            self.xor = self.eval(rest, self.scope)
        elif lw == '.byte':
            for a in self.split_args(rest):
                if a.startswith('"'):
                    self.emit(a[1:-1].encode('latin-1'))
                else:
                    self.emit([self.eval(a, self.scope) & 0xFF])
        elif lw == '.word':
            for a in self.split_args(rest):
                v = self.eval(a, self.scope) & 0xFFFF
                self.emit([v & 0xFF, v >> 8])
        elif lw == '.res':
            a = self.split_args(rest)
            fill = self.eval(a[1], self.scope) if len(a) > 1 else 0xFF
            self.emit([fill] * self.eval(a[0], self.scope))
        elif lw == '.incbin':
            a = self.split_args(rest)
            fn = os.path.join(base, a[0].strip('"'))
            with open(fn, 'rb') as f:
                data = f.read()
            ofs = self.eval(a[1], self.scope) if len(a) > 1 else 0
            ln = self.eval(a[2], self.scope) if len(a) > 2 else len(data) - ofs
            if ofs + ln > len(data):
                raise AsmError('.incbin past end of %s' % fn)
            self.emit(data[ofs:ofs + ln])
        elif lw == '.include':
            self.do_file(os.path.join(base, rest.strip().strip('"')))
        elif lw == '.assert':
            a = self.split_args(rest)
            if self.pass_no == 2 and not self.eval(a[0], self.scope):
                raise AsmError('assertion failed: %s' % (a[1] if len(a) > 1 else a[0]))
        else:
            mn = word.upper()
            if mn not in TABLE:
                raise AsmError('unknown instruction %s' % word)
            mode, v = self.operand(mn, rest, self.scope)
            if mode not in TABLE[mn]:
                raise AsmError('%s does not support mode %s' % (mn, mode))
            op = TABLE[mn][mode] ^ self.xor
            n = SIZE[mode]
            if n == 1:
                self.emit([op])
            elif mode == 'rel':
                d = v - (self.pc + 2)
                if self.pass_no == 2 and not -128 <= d <= 127:
                    raise AsmError('branch out of range')
                self.emit([op, d & 0xFF])
            elif n == 2:
                if self.pass_no == 2 and not 0 <= v <= 0xFF:
                    raise AsmError('operand out of byte range: $%X' % v)
                self.emit([op, v & 0xFF])
            else:
                self.emit([op, v & 0xFF, (v >> 8) & 0xFF])


def main():
    args = sys.argv[1:]
    defines = {}
    listing = None
    while '-D' in args:
        k = args.index('-D')
        n, v = args[k + 1].split('=')
        defines[n] = int(v, 0)
        del args[k:k + 2]
    src, dst = args[0], args[1]
    asm = Assembler(defines)
    try:
        data = asm.run(src)
    except AsmError as e:
        sys.exit('error: %s' % e)
    with open(dst, 'wb') as f:
        f.write(data)
    print('%s: %d bytes' % (dst, len(data)))


if __name__ == '__main__':
    main()
