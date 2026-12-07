"""Read the menu's game tables from a DGUN-2573 flash dump.

Shared by catalog.py, bootgame.py and progress.py.
"""
BASE = 0x70000
NAMES = 0x70680
LIST_MAIN = 0x702D8
COUNT = 0x7023B
RECPTR = 0x71145
NREC = 248
PRODUCTS = 0x70202


def names(rom):
    out, i = [], NAMES
    while True:
        j = rom.index(b'\xff', i)
        s = rom[i:j]
        if not s or not all(32 <= c < 127 for c in s):
            return out
        out.append(s.decode())
        i = j + 1


def lists(rom):
    """Game lists in ROM order: list of [record numbers]. List 0 is the main list."""
    out, a = [], LIST_MAIN
    while a < NAMES:
        ents = []
        while rom[a:a + 2] != b'\xff\xff':
            ents.append(rom[a + 2])
            a += 4
        out.append(ents)
        a += 2
    return out


class Record:
    def __init__(self, k, raw, name):
        self.num, self.raw, self.name = k, raw, name
        self.prg_shift = raw[0]
        self.prg_size = 0x2000 * (0x40 >> raw[0])
        self.chr_size_code = raw[2]
        self.prg = (raw[4] | raw[5] << 8) * 0x1000
        self.chr_word = raw[6] | raw[7] << 8
        # The launcher splits the CHR word into $4100/$2018/$201A so that it
        # counts 4 KiB units of the 2bpp address space; games that switch the
        # VT32 to 4bpp graphics fetch from twice that address.  Which one a
        # game uses is decided by the game, so both candidates are kept.
        self.chr_2bpp = self.chr_word * 0x1000
        self.chr_4bpp = self.chr_word * 0x2000
        self.chr = None          # filled in by locate_chr()
        self.chr_banks = raw[8], raw[9]
        self.mode = raw[10]
        self.mirror = raw[11]


def records(rom):
    nm = names(rom)
    out = []
    for k in range(NREC):
        p = rom[RECPTR + 2 * k] | rom[RECPTR + 2 * k + 1] << 8
        o = BASE + p - 0x8000
        out.append(Record(k, bytes(rom[o:o + 12]), nm[k]))
    return out


def erased(rom, a, n):
    return rom[a:a + n].count(0xFF) == n


def status(rom):
    """record -> where the menu can reach it."""
    ls = lists(rom)
    count = rom[COUNT]
    main = ls[0]
    st = {}
    for pos, k in enumerate(main):
        st.setdefault(k, 'menu #%d' % (pos + 1) if pos < count else 'hidden (main list #%d)' % (pos + 1))
    for p, l in enumerate(ls[1:], 1):
        for k in l:
            st.setdefault(k, 'product %d only' % p)
    return st


def locate_chr(rom, recs):
    """Pick each record's CHR address: the candidate that holds data, is not
    another game's program, and lies nearest the record's own program."""
    prg = [(r.prg, r.prg + r.prg_size) for r in recs if not erased(rom, r.prg, r.prg_size)]

    def ok(a):
        return a < len(rom) and not erased(rom, a, 0x1000) and not any(s <= a < e for s, e in prg)

    for r in recs:
        c = [a for a in (r.chr_2bpp, r.chr_4bpp) if ok(a)]
        r.chr = min(c, key=lambda a: abs(a - r.prg)) if c else None
        r.chr_scale = None if r.chr is None else (1 if r.chr == r.chr_2bpp else 2)
