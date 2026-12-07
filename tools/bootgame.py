#!/usr/bin/env python3
"""Boot any of the 248 launch records in furb_cli, including hidden ones.

The menu's first list entry (ROM $702D8) is patched to point at record N,
then Start is pressed on the menu so the real launcher starts the game.
Frames are written as PNG.

Usage: bootgame.py ROM.bin N OUTDIR [--furb PATH] [--frames 2400]
                   [--dump 1000,1350,...] [--input "..."]
"""
import argparse
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from mkhdr import header  # noqa: E402

LIST0 = 0x702D8           # first entry of the main game list
NAME_TABLE = 0x70680      # $FF-terminated names, record order


def record_names(rom):
    names, i = [], NAME_TABLE
    while True:
        j = rom.index(b'\xff', i)
        s = rom[i:j]
        if not s or not all(32 <= c < 127 for c in s):
            return names
        names.append((i, s.decode()))
        i = j + 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('rom')
    ap.add_argument('record', type=int)
    ap.add_argument('outdir')
    ap.add_argument('--furb', default=os.environ.get('FURB_CLI', 'furb_cli'))
    ap.add_argument('--frames', type=int, default=2400)
    ap.add_argument('--dump', default='1000,1350,1650,1950,2399')
    ap.add_argument('--input', default='200-205:Start;1400-1405:Start;1700-1705:A;2000-2005:Start')
    a = ap.parse_args()
    rom = bytearray(open(a.rom, 'rb').read())
    names = record_names(rom)
    ofs, name = names[a.record]
    ptr = ofs - 0x70000 + 0x8000
    rom[LIST0:LIST0 + 4] = bytes([ptr & 0xFF, ptr >> 8, a.record, 0])
    os.makedirs(a.outdir, exist_ok=True)
    with tempfile.TemporaryDirectory() as td:
        nes = os.path.join(td, 'game.nes')
        with open(nes, 'wb') as f:
            f.write(header(len(rom)) + rom)
        subprocess.run([a.furb, nes, '--frames', str(a.frames), '--dump', a.dump,
                        '--input', a.input, '--out', os.path.join(td, 'f'), '--quiet', '--no-save'],
                       check=True)
        from PIL import Image
        for fn in sorted(os.listdir(td)):
            if fn.endswith('.ppm'):
                Image.open(os.path.join(td, fn)).save(
                    os.path.join(a.outdir, '%03d_%s.png' % (a.record, fn[2:-4])))
    print('%d %s' % (a.record, name))


if __name__ == '__main__':
    main()
