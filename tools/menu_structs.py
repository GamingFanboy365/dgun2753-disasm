"""Decoders for the structured data in the menu bank (ROM $70000-$7BFFF).

gen_menu_data.py calls structs(rom, names) and gets {ROM offset: (label,
lines, size)}; each entry is emitted in place of raw hex.  The formats were
worked out from the menu code (see the comments in src/menu/code.s):

* Screen descriptors (bank $38, $8016): read by ReadScreenBanks/ReadScreenHeader.
* Object sets, animation lists and metasprite frames: UpdateSprites/DrawMetaSprite.
* Screen palettes (128 bytes), split tables (0-terminated), name tables
  (1024 bytes raw, or RLE: n < $80 = repeat the next byte n times,
  n >= $80 = n & $7F literal bytes, 0 = end; every data byte is XORed with $FF).
* Font maps (bank $3A, $8E53): top and bottom tile of each character $20-$5F,
  one map per product (LoadProductConfig copies it to $03D8).
* Selector animations (UpdateSelectorScreen, unused states 2 and 3): scene
  table ($808E), scenes, 8-byte animation steps, frame lists and tile blocks
  (banks $3A and $3B).
* Preview pictures: an 8x8 tile map (banks $3C/$3D) and a 32-byte palette
  (bank $39) for every launch record, found through the table at $EAC5.
"""

BASE = 0x70000


def off(bank, ptr):
    """ROM offset of CPU address ptr with bank `bank` ($38-$3D) at $8000 and the next bank at $A000."""
    return BASE + (bank - 0x38) * 0x2000 + (ptr - 0x8000)


def w16(rom, o):
    return rom[o] | rom[o + 1] << 8


def hx(bs):
    return ', '.join('$%02X' % b for b in bs)


def rle_commands(rom, o):
    """[(offset, raw bytes, decoded bytes, kind)], total length."""
    cmds = []
    s = o
    while True:
        n = rom[o]
        if n == 0:
            cmds.append((o, rom[o:o + 1], b'', 'end'))
            o += 1
            break
        if n < 0x80:
            raw = rom[o:o + 2]
            cmds.append((o, raw, bytes([raw[1] ^ 0xFF]) * n, 'run'))
            o += 2
        else:
            k = n & 0x7F
            raw = rom[o:o + 1 + k]
            cmds.append((o, raw, bytes(b ^ 0xFF for b in raw[1:]), 'lit'))
            o += 1 + k
    return cmds, o - s


def structs(rom, names):
    S = {}

    def add(o, label, lines, size):
        if o in S:
            return
        S[o] = (label, lines, size)

    # ---------------------------------------------------------- selector animations
    # UpdateSelectorScreen (unused states 2 and 3) animates rectangular blocks of
    # background tiles.  Scene table ($808E, indexed by $0098) -> scene: 4-byte
    # entries (animation, page $0066, screen $006B) -> animation: 8-byte steps
    # (frame list, x, y, width, height, frames per picture, next step or $FF) ->
    # frame list: 4-byte entries (tile block, bank - $38, 0) up to $FFFF ->
    # tile block: width x height tiles (height - 2 rows when height >= 32), then
    # (width / 4) x (height / 4) attribute bytes (DrawTileBlock).
    st = off(0x38, 0x808E)
    scenes = [w16(rom, st + 2 * i) for i in range(4)]
    add(st, 'SelectorSceneTable',
        ['; scene of each selector screen ($0098): state 3 uses 0, state 2 uses 3.',
         '; Screen 0\'s descriptor pointer ($808E) also points here, so screen 0 has no real descriptor.'] +
        ['    .word SelectorScene_%04X   ; %d' % (p, i) for i, p in enumerate(scenes)], 8)
    sel_anims = {}
    for p in sorted(set(scenes)):
        o = off(0x38, p)
        ents = []
        while True:
            e = rom[o + 4 * len(ents):o + 4 * len(ents) + 4]
            ents.append(e)
            if any(off(0x38, w16(x, 0)) <= o + 4 * len(ents) for x in ents):
                break
        lines = ['; selector scene: animation, page ($0066), screen ($006B)']
        for k, e in enumerate(ents):
            sel_anims[w16(e, 0)] = True
            lines.append('    .word SelectorAnim_%04X\n    .byte $%02X, $%02X   ; slot entry %d'
                         % (w16(e, 0), e[2], e[3], k))
        add(o, 'SelectorScene_%04X' % p, lines, 4 * len(ents))
    # an animation's steps run up to the next animation or frame list
    flists = {}
    anim_steps = {}
    first_lists = [off(0x38, w16(rom, off(0x38, a))) for a in sel_anims]
    for a in sorted(sel_anims):
        o = off(0x38, a)
        steps = []
        while True:
            e = rom[o + 8 * len(steps):o + 8 * len(steps) + 8]
            steps.append(e)
            nxt = o + 8 * len(steps)
            bounds = [off(0x38, x) for x in sel_anims if off(0x38, x) > o] + \
                     [off(0x38, w16(s, 0)) for s in steps] + first_lists
            if any(o < b <= nxt for b in bounds):
                break
        anim_steps[a] = steps
        lines = ['; selector animation: frame list, x, y, width, height (tiles), frames per picture, next step']
        for k, e in enumerate(steps):
            flists.setdefault(w16(e, 0), []).append(e)
            lines.append('    .word SelectorFrames_%04X\n    .byte %d, %d, %d, %d, %d, $%02X   ; step %d%s' % (
                w16(e, 0), e[2], e[3], e[4], e[5], e[6], e[7], k,
                '' if e[7] == 0xFF else ' (then step %d)' % e[7]))
        add(o, 'SelectorAnim_%04X' % a, lines, 8 * len(steps))
    blocks = {}
    for p, users in sorted(flists.items()):
        o = off(0x38, p)
        ents = []
        while rom[o + 4 * len(ents) + 1] != 0xFF:
            ents.append(rom[o + 4 * len(ents):o + 4 * len(ents) + 4])
        width, height = users[0][4], users[0][5]
        lines = ['; selector frame list: tile block, bank - $38, 0; $FFFF ends (%s)'
                 % ('empty' if not ents else '%d x %d tiles' % (width, height))]
        for e in ents:
            bp, bb = w16(e, 0), e[2] + 0x38
            blocks.setdefault((off(bb, bp), bp, bb), (width, height))
            lines.append('    .word $%04X\n    .byte $%02X, $%02X' % (bp, e[2], e[3]))
        lines.append('    .word $FFFF')
        add(o, 'SelectorFrames_%04X' % p, lines, 4 * len(ents) + 2)
    starts = sorted(b[0] for b in blocks)
    for (o, bp, bb), (width, height) in sorted(blocks.items()):
        rows = height - 2 if height >= 32 else height
        size = width * rows + (width // 4) * (height // 4)
        lines = ['; tile block, %d x %d tiles, then %d x %d attribute bytes (DrawTileBlock)'
                 % (width, rows, width // 4, height // 4)]
        for r in range(rows):
            lines.append('    .byte %s   ; row %d' % (hx(rom[o + width * r:o + width * r + width]), r))
        a0 = o + width * rows
        for r in range(height // 4):
            lines.append('    .byte %s   ; attributes' % hx(rom[a0 + (width // 4) * r:a0 + (width // 4) * (r + 1)]))
        later = [s for s in starts if s > o]
        gap = later[0] - (o + size) if later else 0
        if 0 < gap <= 16:
            lines.append('    .byte %s   ; not read (padding)' % hx(rom[o + size:o + size + gap]))
            size += gap
        add(o, 'TileBlock_%04X_%02X' % (bp, bb), lines, size)

    # ---------------------------------------------------------- screens
    scr_ptr = [w16(rom, BASE + 2 + 2 * k) for k in range(10)]
    by_ptr = {}
    for k, p in enumerate(scr_ptr):
        by_ptr.setdefault(p, []).append(k)
    screens = []
    for p, ks in sorted(by_ptr.items()):
        o = BASE + p - 0x8000
        d = rom[o:o + 15]
        f = dict(split=w16(d, 0), bgpal=w16(d, 2), nt=w16(d, 4), nt2=w16(d, 6), sppal=w16(d, 8),
                 a=d[10], ntbank=d[11] + 0x38, bank=d[12] + 0x38, spbank=d[13] + 0x38, rle=d[14])
        # Follow the pointers only when the data is laid out the usual way (split table,
        # then palettes, then name table).  The pointers of screens 0-2 (unused menu
        # states) lead into other data, which is why those states show garbled screens.
        valid = False
        if f['bank'] == 0x3A and f['ntbank'] == 0x3A:
            so = off(f['bank'], f['split'])
            n = 0
            while rom[so + n] and n < 64:
                n += 1
            valid = (f['split'] + n + 1 == f['bgpal'] and f['bgpal'] + 128 == f['nt'])
        label = 'Screen_' + '_'.join(str(k) for k in ks)
        lines = [
            '; screen %s%s' % (', '.join(str(k) for k in ks),
                               '' if valid else '  (unused menu states; its pointers lead into other data)'),
            '    .word $%04X        ; +0 scanline split table (bank +12)' % f['split'],
            '    .word $%04X        ; +2 background palettes (bank +12)' % f['bgpal'],
            '    .word $%04X        ; +4 name table (bank +11)' % f['nt'],
            '    .word $%04X        ; +6 copy of the name table pointer ($3C)' % f['nt2'],
            '    .word $%04X        ; +8 sprite palettes (bank +13)' % f['sppal'],
            '    .byte $%02X          ; +10 $0069 (x of the screen\'s first object)' % f['a'],
            '    .byte $%02X, $%02X, $%02X  ; +11 banks - $38: name table, palettes/split, sprite palettes' % tuple(d[11:14]),
            '    .byte $%02X          ; +14 1 = name table is RLE-packed' % f['rle'],
        ]
        add(o, label, lines, 15)
        if valid:
            screens.append((ks, f))

    for ks, f in screens:
        tag = '_'.join(str(k) for k in ks)
        bank = f['bank']
        # split table
        so = off(bank, f['split'])
        n = 0
        while rom[so + n]:
            n += 1
        add(so, 'Screen%s_Splits' % tag,
            ['; scanline split table: ' + ('empty' if n == 0 else '%d entries' % n) + ', 0-terminated (SetScanlineSplit)',
             '    .byte ' + hx(rom[so:so + n + 1])], n + 1)
        # palettes
        po = off(bank, f['bgpal'])
        lines = ['; palettes: 32 groups of 4 colour bytes. LoadBgPalettes and LoadSpritePalettes copy',
                 '; groups 0-15 to $0400-$047F and groups 16-31 to $0480-$04FF.']
        for g in range(32):
            lines.append('    .byte %s   ; group %d' % (hx(rom[po + 4 * g:po + 4 * g + 4]), g))
        add(po, 'Screen%s_Palettes' % tag, lines, 128)
        # name table
        no = off(f['ntbank'], f['nt'])
        if f['rle']:
            cmds, ln = rle_commands(rom, no)
            lines = ['; name table and attributes, RLE-packed (DrawScreenText / RunScreenScript):',
                     '; n < $80: repeat the next byte n times; n >= $80: n & $7F literal bytes;',
                     '; 0: end.  Every data byte is stored XORed with $FF.  Unpacks to 1024 bytes.']
            pos = 0
            for co, raw, dec, kind in cmds:
                if kind == 'end':
                    lines.append('    .byte $00              ; end')
                    continue
                if kind == 'run':
                    c = 'VRAM +$%03X: %d x tile $%02X' % (pos, len(dec), dec[0])
                else:
                    c = 'VRAM +$%03X: %s' % (pos, ' '.join('%02X' % b for b in dec))
                lines.append('    .byte %s   ; %s' % (hx(raw), c))
                pos += len(dec)
            add(no, 'Screen%s_NameTable' % tag, lines, ln)
        else:
            lines = ['; name table: 30 rows of 32 tiles, then 64 attribute bytes']
            for r in range(32):
                lines.append('    .byte %s   ; %s' % (hx(rom[no + 32 * r:no + 32 * r + 32]),
                                                     'row %d' % r if r < 30 else 'attributes'))
            add(no, 'Screen%s_NameTable' % tag, lines, 1024)

    # ---------------------------------------------------------- object sets
    frames = {}
    tbl = BASE + 0x172
    sets = [w16(rom, tbl + 2 * i) for i in range(2)]
    add(tbl, 'ObjectSets', ['; sprite object set of each menu screen ($8172 + 2 x set)'] +
        ['    .word $%04X' % s for s in sets], 4)
    anims = set()
    for si, s in enumerate(sets):
        o = BASE + s - 0x8000
        n = 1 if si == 0 else 6
        lines = ['; objects, 8 bytes each: animation list, x, attributes, y, -, bank - $38, -']
        for k in range(n):
            e = rom[o + 8 * k:o + 8 * k + 8]
            anims.add((w16(e, 0), e[6] + 0x38))
            lines.append('    .word $%04X\n    .byte %s   ; object %d: x %d, y %d' % (
                w16(e, 0), hx(e[2:8]), k, e[2], e[4]))
        add(o, 'ObjectSet%d' % si, lines, 8 * n)
    for a, b in sorted(anims):
        o = off(b, a)
        lines = ['; animation: frame pointer, frames to show it, frame bank - $38; $FFFF ends']
        k = 0
        while w16(rom, o + 4 * k) != 0xFFFF:
            e = rom[o + 4 * k:o + 4 * k + 4]
            frames[(w16(e, 0), e[3] + 0x38)] = True
            lines.append('    .word $%04X\n    .byte %d, $%02X' % (w16(e, 0), e[2], e[3]))
            k += 1
        lines.append('    .word $FFFF')
        add(o, 'Anim_%04X' % a, lines, 4 * k + 2)
    for (p, b) in sorted(frames):
        o = off(b, p)
        n = rom[o + 2]
        lines = ['; metasprite: 6-byte header (byte 2 = sprite count), then dy, tile, attributes, dx',
                 '    .byte %s' % hx(rom[o:o + 6])]
        for k in range(n):
            e = rom[o + 6 + 4 * k:o + 10 + 4 * k]
            lines.append('    .byte %s   ; (%d, %d) tile $%02X' % (hx(e), e[3], e[0], e[1]))
        add(o, 'Frame_%04X_%02X' % (p, b), lines, 6 + 4 * n)

    # ---------------------------------------------------------- products
    pt = BASE + 0x20E
    prods = [(w16(rom, pt + 4 * i), w16(rom, pt + 4 * i + 2)) for i in range(6)]
    add(pt, 'ProductSettingsTable',
        ['; per product: game-list settings, product text (DrawGameMenu, DrawGameListPage)'] +
        ['    .word Product%d_List, Product%d_Text' % (i, i) for i in range(6)], 24)
    for i, (lp, tp) in enumerate(prods):
        o = BASE + tp - 0x8000
        j = rom.index(b'\xff', o + 5)
        text = rom[o + 5:j].decode('ascii')
        add(o, 'Product%d_Text' % i,
            ['; text drawn on the menu (DrawTextRecord): 5-byte header, then the text',
             '    .byte %s   ; column, row, then 3 bytes' % hx(rom[o:o + 5]),
             '    .byte "%s", $FF' % text], j + 1 - o)
        o = BASE + lp - 0x8000
        d = rom[o:o + 16]
        total = d[0] | d[1] << 8 | d[2] << 16 | d[3] << 24
        add(o, 'Product%d_List' % i,
            ['; game-list settings, copied to $0354-$0363',
             '    .byte %s   ; ListTotal = %s entries claimed' % (hx(d[0:4]), format(total, ',')),
             '    .byte $%02X          ; rows per page' % d[4],
             '    .byte $%02X          ; row spacing - 1' % d[5],
             '    .byte $%02X, $%02X     ; x, y of the first row (in tiles)' % (d[6], d[7]),
             '    .word $%04X        ; game list' % w16(d, 8),
             '    .word $%04X, $%04X ; two more lists (both empty)' % (w16(d, 10), w16(d, 12)),
             '    .word %d           ; RealGameLimit: later entries are random repeats' % w16(d, 14)], 16)

    # ---------------------------------------------------------- font maps
    fp = off(0x3A, 0x9153)
    fonts = [w16(rom, fp + 2 * i) for i in range(6)]
    add(fp, 'FontMapTable', ['; font map of each product (LoadProductConfig)'] +
        ['    .word Font_%04X     ; product %d' % (p, i) for i, p in enumerate(fonts)], 12)
    for p in sorted(set(fonts)):
        o = off(0x3A, p)
        prods = [i for i, q in enumerate(fonts) if q == p]
        lines = ['; font map for product %s: tile for each character $20-$5F, top half then bottom half'
                 % ', '.join(map(str, prods))]
        for half in range(2):
            for r in range(4):
                c0 = 0x20 + 16 * r
                chars = ''.join(chr(c) if c != 0x5C else '\\\\' for c in range(c0, c0 + 16))
                lines.append('    .byte %s   ; %s %s' % (hx(rom[o + 64 * half + 16 * r:o + 64 * half + 16 * r + 16]),
                                                        'top' if half == 0 else 'bottom', chars))
        add(o, 'Font_%04X' % p, lines, 128)

    # ---------------------------------------------------------- previews
    ct = 0x7C000 + 0xEAC5 - 0xC000
    for r in range(len(names)):
        e = rom[ct + 8 * r:ct + 8 * r + 8]
        mp, pp, mb, pb = w16(e, 0), w16(e, 2), e[6] + 0x38, e[7] + 0x38
        mo, po = off(mb, mp), off(pb, pp)
        add(mo, 'PreviewMap_%03d' % r,
            ['; preview of record %d (%s): 8 x 8 tiles (+$C0 when drawn)' % (r, names[r])] +
            ['    .byte %s' % hx(rom[mo + 8 * y:mo + 8 * y + 8]) for y in range(8)], 64)
        add(po, 'PreviewPal_%03d' % r,
            ['; preview palette of record %d (%s): 2 x 16 colour indexes' % (r, names[r]),
             '    .byte %s' % hx(rom[po:po + 16]),
             '    .byte %s' % hx(rom[po + 16:po + 32])], 32)
    return S
