#!/usr/bin/env python3
"""Rebuild the DGUN-2573 flash images from the disassembly and verify them.

The menu bank and the hidden test program are assembled from src/; every
other byte (the games and their graphics) is taken from your own dump, which
is never committed to this repository.  The result must match MAME's SHA-1.

    python3 build.py --set1 path/to/myarcadegamerportable_s29gl256p10tfi01_0001227e.bin
    python3 build.py --set2 path/to/myarcadegamerportabledreamgear_s29gl256p10tfi01_0001227e.bin

Writes build/dgun2573.bin (.nes) and/or build/dgun2573a.bin (.nes).
The .nes files are NES 2.0 (mapper 296, VT32) for Furbtendulator; see README.
"""
import argparse
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, 'tools'))
from asm6502 import Assembler, AsmError  # noqa: E402
from mkhdr import header  # noqa: E402

SETS = {
    'set1': dict(name='dgun2573', menu='src/menu/main.s',
                 sha1='76a18458922e39abe1982f05f184babb5e65acf2'),
    'set2': dict(name='dgun2573a', menu='src/menu_set2/main.s',
                 sha1='c0119a13a47a5b784d0b834d1451973ff0b4a84f'),
}
# (source, ROM offset, size)
PARTS = [('menu', 0x70000, 0x10000), ('src/test/code.s', 0x1FFC000, 0x4000)]


def assemble(path):
    try:
        return Assembler().run(os.path.join(HERE, path))
    except AsmError as e:
        sys.exit('assembly failed: %s' % e)


def build(tag, dump):
    info = SETS[tag]
    rom = bytearray(open(dump, 'rb').read())
    if len(rom) != 0x2000000:
        sys.exit('%s: expected a 32 MiB flash dump, got %d bytes' % (dump, len(rom)))
    for src, ofs, size in PARTS:
        data = assemble(info['menu'] if src == 'menu' else src)
        if len(data) != size:
            sys.exit('%s assembled to %d bytes, expected %d' % (src, len(data), size))
        changed = sum(1 for a, b in zip(rom[ofs:ofs + size], data) if a != b)
        rom[ofs:ofs + size] = data
        print('  %-22s -> ROM $%07X  (%d bytes differ from the dump)' % (
            info['menu'] if src == 'menu' else src, ofs, changed))
    os.makedirs(os.path.join(HERE, 'build'), exist_ok=True)
    out = os.path.join(HERE, 'build', info['name'])
    with open(out + '.bin', 'wb') as f:
        f.write(rom)
    with open(out + '.nes', 'wb') as f:
        f.write(header(len(rom)) + rom)
    sha = hashlib.sha1(rom).hexdigest()
    ok = sha == info['sha1']
    print('  %s.bin sha1 %s  %s' % (info['name'], sha, 'OK' if ok else 'MISMATCH (expected %s)' % info['sha1']))
    return ok


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--set1', help='dgun2573 dump (newer, Panda sports graphics)')
    ap.add_argument('--set2', help='dgun2573a dump (older)')
    a = ap.parse_args()
    if not (a.set1 or a.set2):
        ap.error('give --set1 and/or --set2')
    ok = True
    for tag in ('set1', 'set2'):
        dump = getattr(a, tag)
        if dump:
            print('%s (%s):' % (tag, SETS[tag]['name']))
            ok &= build(tag, dump)
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
