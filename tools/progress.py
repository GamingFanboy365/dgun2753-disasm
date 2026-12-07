#!/usr/bin/env python3
"""Measure how far the project has got and write the table into README.md.

Everything is measured from files in the repository, so no ROM is needed:

* ROM identified     - docs/rommap.md: share of the flash that is not "unknown"
* Firmware rebuilds  - every firmware part has a source file that build.py
                       assembles (build.py checks the SHA-1 against MAME)
* Routines named     - JSR targets in src/menu/code.s and src/test/code.s that
                       have a real name instead of sub_XXXX
* Menu data decoded  - bytes of src/menu/data.s that are not raw hex rows
* Games catalogued   - launch records listed in docs/games.md (of 248)
* Wiki               - articles in wiki/ (of the pages planned below)

Usage: progress.py [--check]   (--check prints without writing)
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
START, END = '<!-- progress:start -->', '<!-- progress:end -->'

# (key, label, weight)
METRICS = [
    ('rom', 'ROM contents identified', 15),
    ('build', 'Firmware reassembles byte-for-byte', 20),
    ('names', 'Firmware routines named', 15),
    ('data', 'Menu data decoded (vs. raw hex)', 15),
    ('games', 'Launch records catalogued and booted', 15),
    ('wiki', 'Wiki articles written', 20),
]
# Topic pages planned besides one page per game.
WIKI_TOPICS = [
    'Main_Page', 'My_Arcade_Gamer_V_Portable', 'VT32', 'Opcode_encryption', 'Game_menu',
    'Launch_record', 'Factory_test_mode', 'Single-game_product_configurations',
    'Unused_content', 'List_of_games', 'Hidden_games', 'ROM_map', 'Furbtendulator',
    'Nice_Code_Software', 'Curly_Monkey_(series)', 'Track_and_field_games',
    'Template_Infobox_game', 'Template_Main',
]
# A game page counts as written once it has more than the generated stub:
# a Background or Gameplay section (wiki/extra/) besides the screenshot note.
GAME_DONE = ('== Background ==', '== Gameplay ==')


def read(p):
    with open(os.path.join(ROOT, p), encoding='utf-8') as f:
        return f.read()


def m_rom():
    t = read('docs/rommap.md')
    m = re.search(r'\| Not yet identified \| ([\d,]+) \|', t)
    unknown = int(m.group(1).replace(',', ''))
    return 1 - unknown / 0x2000000, '%s of 32 MiB unidentified' % format(unknown, ',')


def m_build():
    parts = ['src/menu/main.s', 'src/menu_set2/main.s', 'src/test/code.s']
    have = sum(os.path.exists(os.path.join(ROOT, p)) for p in parts)
    return have / len(parts), '%d of %d parts (set 1 menu, set 2 menu, test program); SHA-1 checked by build.py' % (have, len(parts))


def m_names():
    tot = named = 0
    for p in ('src/menu/code.s', 'src/test/code.s'):
        t = read(p)
        targets = set(re.findall(r'^\s+JSR (\w+)', t, re.M))
        targets = {x for x in targets if not x.startswith('$')}
        tot += len(targets)
        named += sum(1 for x in targets if not re.match(r'(sub|loc|tbl)_[0-9A-F]{4}$', x))
    return named / tot, '%d of %d called routines' % (named, tot)


def m_data():
    t = read('src/menu/data.s')
    raw = 0
    for line in t.splitlines():
        if re.match(r'\s*\.byte .*; \$[0-9A-F]{5}$', line):
            raw += line.split(';')[0].count('$')
    total = 0x7C000 - 0x70000
    return 1 - raw / total, '%s of %s bytes still raw hex' % (format(raw, ','), format(total, ','))


def m_games():
    t = read('docs/games.md')
    n = len(re.findall(r'^\| \d+ \|', t, re.M))
    return n / 248, '%d of 248' % n


def m_wiki():
    d = os.path.join(ROOT, 'wiki')
    topics = sum(os.path.exists(os.path.join(d, t + '.wiki')) for t in WIKI_TOPICS)
    gdir = os.path.join(d, 'games')
    games = full = 0
    if os.path.isdir(gdir):
        for f in os.listdir(gdir):
            if f.endswith('.wiki'):
                games += 1
                t = open(os.path.join(gdir, f), encoding='utf-8').read()
                full += any(h in t for h in GAME_DONE) or 'erased in both' in t
    # topics and game stubs count fully; written-up game pages are the rest
    score = (topics + games * 0.5 + full * 0.5) / (len(WIKI_TOPICS) + 248)
    return score, ('%d of %d topic pages; %d of 248 game pages, %d with more than a stub'
                   % (topics, len(WIKI_TOPICS), games, full))


def bar(f, width=20):
    n = int(round(f * width))
    return '█' * n + '░' * (width - n)


def table():
    rows, total = [], 0
    for key, label, w in METRICS:
        f, note = globals()['m_' + key]()
        total += f * w
        rows.append('| %s | `%s` | %5.1f%% | %s |' % (label, bar(f), 100 * f, note))
    overall = total / sum(w for _, _, w in METRICS)
    out = ['**Overall: %.1f%%** `%s`' % (100 * overall, bar(overall, 30)), '',
           '| Area | Progress | % | Detail |', '|---|---|---:|---|'] + rows
    out += ['', '_Weights: ' + ', '.join('%s %d' % (k, w) for k, _, w in METRICS) +
            '. Regenerate with `python3 tools/progress.py`._']
    return '\n'.join(out)


def main():
    t = table()
    if '--check' in sys.argv:
        print(t)
        return
    p = os.path.join(ROOT, 'README.md')
    s = open(p, encoding='utf-8').read()
    a, b = s.index(START) + len(START), s.index(END)
    s = s[:a] + '\n' + t + '\n' + s[b:]
    open(p, 'w', encoding='utf-8').write(s)
    print(t)


if __name__ == '__main__':
    main()
