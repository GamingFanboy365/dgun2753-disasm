#!/usr/bin/env python3
"""Generate the per-game wiki pages, wiki/List_of_games.md and the screenshots.

Pages are put together in MediaWiki markup and written as GitHub Markdown by
wiki2md.py (pandoc -f gfm -t mediawiki turns them back into wikitext).

Usage: gen_wiki.py ROM [--shots DIR]

DIR holds bootgame.py output (NNN_f1000.png ... NNN_f2399.png). When it is
given, one title and one gameplay picture per game are copied to wiki/images/.
Descriptions come from tools/wiki_notes.txt; extra hand-written text for a game
goes in wiki/extra/<page name>.wiki and is pasted into its page, followed by
wiki/extra/bootleg/<page name>.wiki (written by gen_bootleg.py).
"""
import argparse
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import romdb  # noqa: E402
import wiki2md  # noqa: E402

GENRES = {
    'action': 'Action games', 'platform': 'Platform games', 'shooter': 'Shooting games',
    'maze': 'Maze games', 'puzzle': 'Puzzle games', 'racing': 'Racing games',
    'sports': 'Sports games', 'board': 'Board games', 'cards': 'Card games',
    'casino': 'Casino games', '-': None,
}
SMALL = {'And', 'Of', 'In', 'The', 'Vs'}


def title_case(name):
    words = name.title().split()
    out = []
    for i, w in enumerate(words):
        if i and w in SMALL:
            w = w.lower()
        out.append(w)
    s = ' '.join(out).replace("'S", "'s")
    return s.replace('U F O', 'UFO').replace('Iq ', 'IQ ').replace('F22', 'F-22').replace('Pjcc', 'PJCC')


def page_names(recs):
    base = [title_case(r.name) for r in recs]
    out = []
    for r, b in zip(recs, base):
        out.append('%s (record %d)' % (b, r.num) if base.count(b) > 1 else b)
    return out


def fname(page):
    """Name of the page's wikitext snippet in wiki/extra/."""
    return page.replace(' ', '_') + '.wiki'


def has_gameplay(page):
    """True if wiki/extra/ has a hand-written Gameplay section for the page."""
    p = os.path.join(ROOT, 'wiki', 'extra', fname(page))
    return os.path.exists(p) and '== Gameplay ==' in open(p, encoding='utf-8').read()


def mdname(page):
    return page.replace(' ', '_') + '.md'


def notes():
    d = {}
    for line in open(os.path.join(HERE, 'wiki_notes.txt'), encoding='utf-8'):
        if line.startswith('#') or not line.strip():
            continue
        k, g, t = line.rstrip('\n').split('\t')
        d[int(k)] = (g, t)
    return d


def where_text(st, r):
    if st is None:
        return 'is not in any of the menu\'s game lists, so it cannot be selected', 'Unlisted games'
    if st.startswith('menu #'):
        return 'is number %s on the 220-game menu' % st[6:], None
    if st.startswith('hidden'):
        pos = st.split('#')[1].rstrip(')')
        return ('is entry %s of the main game list, past the menu\'s 220-game count, '
                'so the menu never shows it' % pos), 'Hidden games'
    return ('is listed only in single-game product configuration %s, which the 220-in-1 '
            'menu never uses' % st.split()[1]), 'Product-only games'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('rom')
    ap.add_argument('--shots')
    a = ap.parse_args()
    rom = open(a.rom, 'rb').read()
    recs = romdb.records(rom)
    romdb.locate_chr(rom, recs)
    st = romdb.status(rom)
    pages = page_names(recs)
    pmap = wiki2md.page_map(['games/' + mdname(p) for p in pages] + ['List_of_games.md'])
    nt = notes()
    gdir = os.path.join(ROOT, 'wiki', 'games')
    idir = os.path.join(ROOT, 'wiki', 'images')
    os.makedirs(gdir, exist_ok=True)
    os.makedirs(idir, exist_ok=True)
    rows = []
    for r, page in zip(recs, pages):
        genre, desc = nt[r.num]
        missing = romdb.erased(rom, r.prg, r.prg_size)
        w, cat = where_text(st.get(r.num), r)
        imgs = []
        if a.shots and not missing:
            for tag, fr in (('title', '1000'), ('game', '2399')):
                src = os.path.join(a.shots, '%03d_f%s.png' % (r.num, fr))
                dst = 'Rec_%03d_%s.png' % (r.num, tag)
                if os.path.exists(src):
                    shutil.copyfile(src, os.path.join(idir, dst))
        for tag in ('title', 'game'):
            if os.path.exists(os.path.join(idir, 'Rec_%03d_%s.png' % (r.num, tag))):
                imgs.append('Rec_%03d_%s.png' % (r.num, tag))
        preview = 'Preview_%03d.png' % r.num
        if not os.path.exists(os.path.join(idir, preview)):
            preview = None
        if missing and preview:
            imgs = [preview]
        same = [p for q, p in zip(recs, pages) if q.name == r.name and q.num != r.num]
        L = []
        if same:
            L.append("''For the other game named %s, see [[%s]].''" % (title_case(r.name), same[0]))
            L.append('')
        L += ['{{Infobox game',
              '| title       = %s' % title_case(r.name),
              '| image       = %s' % (imgs[0] if imgs else ''),
              '| caption     = %s' % ('Unused menu preview' if missing and imgs else 'Title screen' if imgs else ''),
              '| record      = %d' % r.num,
              '| menu        = %s' % (st.get(r.num) or 'none (unlisted)'),
              '| genre       = %s' % ('' if genre == '-' else genre),
              '| prg         = $%07X (%d KiB)' % (r.prg, r.prg_size // 1024),
              '| chr         = %s' % ('$%07X' % r.chr if r.chr is not None else 'unknown'),
              '| data        = %s' % ('erased' if missing else 'present'),
              '}}',
              "'''%s''' (shown in the menu's name table as \"%s\") is a game on the "
              "[[My Arcade Gamer V Portable]]. Its [[launch record]] is number %d, and it %s." % (
                  title_case(r.name), r.name, r.num, w),
              '']
        if missing:
            L += ['The record points at ROM $%07X, but that area of the flash is erased in both '
                  'known dumps, so the game is not on the system. Launching it gives a black screen. '
                  'See [[Unused content]].' % r.prg, '']
        if preview:
            L += ['== Unused menu preview ==']
            if not missing:
                L += ['[[File:%s|frame|left|The preview picture the menu has for this game]]' % preview]
            L += [
                  'The menu keeps a 64×64 preview picture for every launch record, and shows the one for '
                  'the game under the cursor. This game is never on a menu page, so its picture is never '
                  'shown. It was viewed by patching the menu\'s game list in an emulator. See '
                  '[[Unused content#Unused preview pictures]].' + (
                      ' The picture is the only part of the game left on the flash.' if missing else '')]
            L += ['{{clear}}', ''] if not missing else ['']
        elif not has_gameplay(page):
            L += ['== Description ==', desc + ' (From the [[Furbtendulator]] screenshots; the game has not been documented in detail yet.)', '']
        for sub in ('', 'bootleg'):
            extra = os.path.join(ROOT, 'wiki', 'extra', sub, fname(page))
            if os.path.exists(extra):
                L += [open(extra, encoding='utf-8').read().rstrip(), '']
        L += ['== Technical data ==',
              '{| class="wikitable"',
              '! Byte !! Value !! Meaning',
              '|-', '| 0 || $%02X || PRG size: %d KiB (written to $410B)' % (r.raw[0], r.prg_size // 1024),
              '|-', '| 2 || $%02X || CHR size bits (written to $201A)' % r.raw[2],
              '|-', '| 4-5 || $%04X || PRG offset ÷ $1000 → $%07X' % (r.raw[4] | r.raw[5] << 8, r.prg),
              '|-', '| 6-7 || $%04X || CHR offset word → $%07X (2bpp) or $%07X (4bpp)' % (r.chr_word, r.chr_2bpp, r.chr_4bpp),
              '|-', '| 8-9 || $%02X $%02X || initial CHR banks (0 = keep MMC3 defaults)' % tuple(r.raw[8:10]),
              '|-', '| 10 || $%02X || mapper mode ($411D)' % r.raw[10],
              '|-', '| 11 || $%02X || mirroring ($A000); bit 4: CHR word ÷ 2 is left in $FB for the game' % r.raw[11],
              '|}', '']
        if imgs:
            L += ['== Gallery ==', '<gallery>'] + ['%s|%s' % (i, 'Title screen' if 'title' in i else 'About 40 seconds in') for i in imgs] + ['</gallery>', '']
        L += ['== See also ==', '* [[List of games]]', '* [[Launch record]]']
        if cat:
            L.append('* [[Unused content]]')
        L += ['', '[[Category:Games]]']
        if GENRES.get(genre):
            L.append('[[Category:%s]]' % GENRES[genre])
        if cat:
            L.append('[[Category:%s]]' % cat)
        if missing:
            L.append('[[Category:Missing games]]')
        with open(os.path.join(gdir, mdname(page)), 'w', encoding='utf-8') as f:
            f.write(wiki2md.convert('\n'.join(L) + '\n', 'games/' + mdname(page), pmap))
        rows.append((r, page, genre, st.get(r.num), missing))

    # List of games
    L = ['The [[My Arcade Gamer V Portable]] has 248 [[launch record]]s. The menu shows 220 of them;',
         'the rest are hidden, unlisted, or point at erased flash (see [[Unused content]]).',
         'Generated by <code>tools/gen_wiki.py</code>.', '',
         '{| class="wikitable sortable"',
         '! Menu # !! Record !! Game !! Genre !! Status']
    order = sorted(rows, key=lambda t: (0, int(t[3][6:])) if t[3] and t[3].startswith('menu #') else (1, t[0].num))
    for r, page, genre, s, missing in order:
        num = s[6:] if s and s.startswith('menu #') else '—'
        status = ('erased (missing)' if missing else
                  'on the menu' if s and s.startswith('menu #') else
                  'hidden' if s and s.startswith('hidden') else
                  'product only' if s else 'unlisted')
        L += ['|-', '| %s || %d || [[%s]] || %s || %s' % (num, r.num, page, '' if genre == '-' else genre, status)]
    L += ['|}', '', '[[Category:Lists]]']
    with open(os.path.join(ROOT, 'wiki', 'List_of_games.md'), 'w', encoding='utf-8') as f:
        f.write(wiki2md.convert('\n'.join(L) + '\n', 'List_of_games.md', pmap))
    print('%d game pages' % len(rows))


if __name__ == '__main__':
    main()
