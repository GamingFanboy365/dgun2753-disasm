#!/usr/bin/env python3
"""Wrap a raw 32 MiB DGUN-2573 flash dump as an NES 2.0 file for Furbtendulator.

NES 2.0 mapper 296 (V.R. Technology VT32), console type $09 (VT32),
all data in PRG-ROM (the VT32 fetches CHR from the same flash),
8 KiB PRG-RAM at $6000 (the menu copies its NMI hook to $6100) and
8 KiB CHR-RAM (used when $411D bit 2 is set).

Usage: mkhdr.py FLASH.bin OUT.nes
"""
import sys

MAPPER = 296


def header(prg_bytes):
    n = prg_bytes // 16384
    h = bytearray(16)
    h[0:4] = b'NES\x1a'
    h[4] = n & 0xFF
    h[9] = (n >> 8) & 0x0F
    h[6] = (MAPPER & 0x0F) << 4
    h[7] = (MAPPER & 0xF0) | 0x08 | 0x03      # NES 2.0, extended console type
    h[8] = (MAPPER >> 8) & 0x0F
    h[10] = 0x07                               # 8 KiB PRG-RAM
    h[11] = 0x07                               # 8 KiB CHR-RAM
    h[13] = 0x09                               # VT32
    return bytes(h)


def main():
    src, dst = sys.argv[1], sys.argv[2]
    d = open(src, 'rb').read()
    with open(dst, 'wb') as f:
        f.write(header(len(d)) + d)


if __name__ == '__main__':
    main()
