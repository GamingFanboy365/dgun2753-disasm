#!/usr/bin/env python3
"""Write wiki/extra/bootleg/<page>.wiki: a Background section for each game
that tools/bootleg_map.txt links to a BootlegGames Wiki entry.

Usage: gen_bootleg.py EXPORT.xml ROM

EXPORT.xml is a MediaWiki XML export of the BootlegGames Wiki's Nice Code
Software pages (Special:Export). It is not part of this repository. The text
quoted from it is CC BY-SA 3.0 (Fandom's licence for wiki text).
"""
import os
import re
import sys
import urllib.parse
import xml.etree.ElementTree as ET

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import romdb  # noqa: E402
from gen_wiki import page_names, fname  # noqa: E402

BASE = 'https://bootleggames.fandom.com/wiki/'
ABBR = ('Ltd.', 'e.g.', 'i.e.', 'vs.', 'Co.', 'Inc.', 'Dr.', 'Mr.', 'St.')


def clean(t):
    t = re.sub(r'<ref[^>]*/>', '', t)
    t = re.sub(r'<ref.*?</ref>', '', t, flags=re.S)
    t = re.sub(r'<!--.*?-->', '', t, flags=re.S)
    t = re.sub(r'<gallery>.*?</gallery>', '', t, flags=re.S)
    t = re.sub(r'\[\[(?:File|Image):[^\]]*\]\]', '', t)
    t = re.sub(r'\{\{(?:WP|Wp)\|([^}|]*)(?:\|[^}]*)?\}\}', r'\1', t)
    t = re.sub(r'\{\{Mousetext\|([^}|]*)\|[^}]*\}\}', r'\1', t)
    t = re.sub(r'\{\{[^}]*\}\}', '', t)
    t = re.sub(r'\[\[(?:[^\]|]*\|)?([^\]]*)\]\]', r'\1', t)
    t = re.sub(r'\[https?://\S+ ([^\]]*)\]', r'\1', t)
    t = re.sub(r"'''", '', t)
    t = re.sub(r'^\s*[:*].*$', '', t, flags=re.M)      # hatnotes and lists
    t = re.sub(r'<[^>]+>', '', t)
    return ' '.join(t.split())


def sentences(t, n=2, limit=420):
    for a in ABBR:
        t = t.replace(a, a.replace('.', '\x00'))
    parts = re.split(r'(?<=[.!?])\s+(?=[A-Z"\'(])', t)
    out = ''
    for p in parts[:n]:
        if out and len(out) + len(p) > limit:
            break
        out = (out + ' ' + p).strip()
    return out.replace('\x00', '.')


def load(path):
    r = ET.parse(path).getroot()
    ns = r.tag.split('}')[0] + '}'
    secs = {}
    for p in r.iter(ns + 'page'):
        title = p.find(ns + 'title').text
        page = title.split('/', 1)[1] if '/' in title else title
        text = p.find(ns + 'revision/' + ns + 'text').text or ''
        cur, parent = None, None
        for line in text.split('\n'):
            m = re.match(r'^(={2,4})\s*(.*?)\s*\1\s*$', line)
            if m:
                lev, h = len(m.group(1)), m.group(2)
                if lev == 2:
                    parent = h
                    cur = secs.setdefault((page, h, '-'), [])
                else:
                    cur = secs.setdefault((page, parent, h), [])
            elif cur is not None:
                cur.append(line)
    return {k: clean('\n'.join(v)) for k, v in secs.items()}


def url(page, anchor):
    p = 'Nice_Code_Software/' + page.replace(' ', '_')
    return BASE + urllib.parse.quote(p, safe='/_(),') + '#' + urllib.parse.quote(anchor.replace(' ', '_'), safe='_(),')


def main():
    secs = load(sys.argv[1])
    rom = open(sys.argv[2], 'rb').read()
    recs = romdb.records(rom)
    pages = page_names(recs)
    out = os.path.join(ROOT, 'wiki', 'extra', 'bootleg')
    os.makedirs(out, exist_ok=True)
    n = 0
    for line in open(os.path.join(HERE, 'bootleg_map.txt'), encoding='utf-8'):
        if line.startswith('#') or not line.strip():
            continue
        rec, page, sec, var, conf = line.rstrip('\n').split('\t')
        rec = int(rec)
        intro = secs.get((page, sec, '-'))
        if intro is None:
            sys.exit('not in export: %s / %s' % (page, sec))
        vtext = None
        if var != '-':
            vtext = secs.get((page, sec, var))
            if vtext is None:
                sys.exit('not in export: %s / %s / %s' % (page, sec, var))
        title = 'Nice Code Software/%s' % page
        ref = '<ref name="bgw">[%s %s], BootlegGames Wiki (text CC BY-SA 3.0).</ref>' % (url(page, var if var != '-' else sec), title)
        L = ['== Background ==']
        group = page.startswith('Casino')
        if group:
            L.append("The BootlegGames Wiki lists ''%s'' in the ''%s'' section of its page on "
                     "[[Nice Code Software]]'s casino and casual games.%s" % (var, sec, ref))
            if intro:
                L.append("It describes that group of games as follows:")
                L.append('<blockquote>%s</blockquote>' % sentences(intro))
                L.append("and this version:")
            else:
                L.append("It describes this version as follows:")
            L.append('<blockquote>%s</blockquote>' % sentences(vtext))
        elif var == '-':
            L.append("The BootlegGames Wiki lists ''%s'' among the games of [[Nice Code Software]].%s "
                     "It describes the game as follows:" % (sec, ref))
            L.append('<blockquote>%s</blockquote>' % sentences(intro))
        else:
            L.append("The BootlegGames Wiki lists ''%s'' as a version of ''%s'', one of the games of "
                     "[[Nice Code Software]].%s It describes the original game and this version as follows:"
                     % (var, sec, ref))
            L.append('<blockquote>%s</blockquote>' % sentences(intro))
            if vtext:
                L.append("''%s'':" % var)
                L.append('<blockquote>%s</blockquote>' % sentences(vtext))
            else:
                L.append("(The wiki gives no further description of ''%s''.)" % var)
        if conf != 'sure':
            L.append("''This entry was matched by name. Whether this record is exactly the version described "
                     "has not been checked.''")
        L += ['', '== References ==', '<references/>']
        with open(os.path.join(out, fname(pages[rec])), 'w', encoding='utf-8') as f:
            f.write('\n'.join(L) + '\n')
        n += 1
    print('%d background sections' % n)


if __name__ == '__main__':
    main()
