#!/usr/bin/env python3
"""Convert the wikitext used by this project's pages into GitHub Markdown.

The wiki pages are written in a small subset of MediaWiki markup (headings,
bold/italic, [[links]], [[File:...]] images, {| tables |}, <gallery>,
<ref> footnotes, {{Infobox game}}, {{main}}).  GitHub cannot show that
properly (images and links resolve against the wrong folder and galleries
and templates print as text), so the wiki is kept as Markdown instead.  To
get MediaWiki markup back, run pandoc:

    pandoc -f gfm -t mediawiki wiki/Unused_content.md

Used by gen_wiki.py.  As a script it converts .wiki files in place:

    wiki2md.py FILE.wiki...      (writes FILE.md next to each)
"""
import os
import re
import sys

WIKI = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'wiki')


# ---------------------------------------------------------------- page map
def key(title):
    t = title.strip().replace('_', ' ')
    t = re.sub(r'\s+', ' ', t)
    return t[:1].upper() + t[1:]


def page_map(extra=()):
    """Title -> path relative to wiki/ of every page (existing .md or .wiki, plus extra)."""
    out = {}
    for sub in ('', 'games'):
        d = os.path.join(WIKI, sub)
        if not os.path.isdir(d):
            continue
        for fn in os.listdir(d):
            base, ext = os.path.splitext(fn)
            if ext not in ('.md', '.wiki') or base.startswith('Template_') or base == 'README':
                continue
            out[key(base)] = os.path.join(sub, base + '.md') if sub else base + '.md'
    for rel in extra:
        out[key(os.path.splitext(os.path.basename(rel))[0])] = rel
    out[key('Main Page')] = 'README.md'
    return out


def anchor(text):
    a = text.strip().lower()
    a = re.sub(r'[^\w\- ]', '', a)
    return a.replace(' ', '-')


def url(path):
    return path.replace('(', '%28').replace(')', '%29').replace(' ', '%20')


# ---------------------------------------------------------------- converter
class Converter:
    def __init__(self, here, pages):
        self.here = here            # path of the output page, relative to wiki/
        self.dir = os.path.dirname(here)
        self.pages = pages
        self.notes = []             # (label, text)
        self.named = {}
        self.cats = []

    # ---- helpers
    def rel(self, target):
        return url(os.path.relpath(target, self.dir or '.').replace(os.sep, '/'))

    def img(self, name):
        return self.rel(os.path.join('images', name))

    def link(self, target, text, html=False):
        target = target.strip()
        frag = ''
        if '#' in target:
            target, frag = target.split('#', 1)
        if not target:
            href = '#' + anchor(frag)
        else:
            p = self.pages.get(key(target))
            if p is None:
                return text
            href = self.rel(p) + ('#' + anchor(frag) if frag else '')
        if html:
            return '<a href="%s">%s</a>' % (href, text)
        return '[%s](%s)' % (text, href)

    def inline(self, s, html=False):
        """Links, formatting, code and $ handling inside a line of text."""
        # code spans first; protect them
        keep = []

        def protect(t):
            keep.append(t)
            return '\x00%d\x00' % (len(keep) - 1)
        s = re.sub(r'<code>(.*?)</code>', lambda m: protect(('<code>%s</code>' if html else '`%s`') % m.group(1)), s)
        # [[File:...]] inline (rare; block images are handled before)
        s = re.sub(r'\[\[File:([^|\]]+)[^\]]*\]\]', lambda m: protect('<img src="%s">' % self.img(m.group(1).strip())), s)
        s = re.sub(r'\[\[Category:([^\]|]+)[^\]]*\]\]', lambda m: (self.cats.append(m.group(1).strip()), '')[1], s)

        def wl(m):
            target, text = m.group(1), m.group(2)
            trail = m.group(3) or ''
            if text is None:
                text = target.split('#')[-1] if target.startswith('#') else target
            return protect(self.link(target, self.inline_fmt(text + trail, html), html))
        s = re.sub(r'\[\[([^|\]]+)(?:\|([^\]]*))?\]\]([a-z]+)?', wl, s)

        def el(m):
            u, text = m.group(1), m.group(2)
            if html:
                return protect('<a href="%s">%s</a>' % (u, self.inline_fmt(text or u, True)))
            return protect('[%s](%s)' % (self.inline_fmt(text, False), u) if text else '<%s>' % u)
        s = re.sub(r'\[(https?://[^\s\]]+)(?: ([^\]]*))?\]', el, s)
        s = self.inline_fmt(s, html)
        s = re.sub(r'\x00(\d+)\x00', lambda m: keep[int(m.group(1))], s)
        s = re.sub(r'\x00(\d+)\x00', lambda m: keep[int(m.group(1))], s)
        return s

    def inline_fmt(self, s, html=False):
        hexwrap = (lambda m: '<code>%s</code>' % m.group(0)) if html else (lambda m: '`%s`' % m.group(0))
        parts = re.split(r'(\x00\d+\x00)', s)
        for i in range(0, len(parts), 2):
            t = parts[i]
            t = re.sub(r'\$[0-9A-F]{2,8}(?:-\$?[0-9A-F]{2,8})?\b', hexwrap, t)
            t = re.sub(r'(?<![`\\])\$(?![0-9A-F]{2,8}(?:-\$?[0-9A-F]{2,8})?`)', r'\\$', t) if not html else t
            t = t.replace("'''''", '***') if not html else t
            if html:
                t = re.sub(r"'''(.+?)'''", r'<b>\1</b>', t)
                t = re.sub(r"''(.+?)''", r'<i>\1</i>', t)
            else:
                t = re.sub(r"'''(.+?)'''", r'**\1**', t)
                t = re.sub(r"''(.+?)''", r'*\1*', t)
            t = t.replace('<br/>', '<br>')
            parts[i] = t
        return ''.join(parts)

    # ---- refs
    def refs(self, s):
        def named_def(m):
            name, body = m.group(1), m.group(2)
            if name not in self.named:
                self.named[name] = name
                self.notes.append((name, body))
            return '[^%s]' % name

        s = re.sub(r'<ref name="([^"]+)">(.*?)</ref>', named_def, s, flags=re.S)
        s = re.sub(r'<ref name="([^"]+)"\s*/>', lambda m: '[^%s]' % m.group(1), s)

        def anon(m):
            label = 'n%d' % (len(self.notes) + 1)
            self.notes.append((label, m.group(1)))
            return '[^%s]' % label
        s = re.sub(r'<ref>(.*?)</ref>', anon, s, flags=re.S)
        return s

    # ---- blocks
    def figure(self, name, caption, width=256, align='right'):
        cap = self.inline(caption, html=True) if caption else ''
        out = '<table align="%s"><tr><td align="center"><img src="%s" width="%d" alt="%s">' % (
            align, self.img(name), width, re.sub(r'<[^>]+>|"', '', cap))
        if cap:
            out += '<br><sub>%s</sub>' % cap
        return out + '</td></tr></table>'

    def gallery(self, lines, per_row=4):
        cells = []
        for ln in lines:
            ln = ln.strip()
            if not ln:
                continue
            name, _, cap = ln.partition('|')
            name = re.sub(r'^(File|Image):', '', name.strip())
            cells.append('<td align="center" valign="top"><img src="%s" width="192"><br><sub>%s</sub></td>' % (
                self.img(name), self.inline(cap, html=True)))
        rows = ['<tr>%s</tr>' % ''.join(cells[i:i + per_row]) for i in range(0, len(cells), per_row)]
        return '<table>%s</table>' % ''.join(rows)

    def infobox(self, body):
        f = {}
        for ln in body.splitlines():
            m = re.match(r'\s*\|\s*(\w+)\s*=\s*(.*)$', ln)
            if m:
                f[m.group(1)] = m.group(2).strip()
        rows = ['<table align="right">', '<tr><th colspan="2">%s</th></tr>' % self.inline(f.get('title', ''), True)]
        if f.get('image'):
            rows.append('<tr><td colspan="2" align="center"><img src="%s" width="256"><br><sub>%s</sub></td></tr>' % (
                self.img(f['image']), self.inline(f.get('caption', ''), True)))
        for k, label in (('record', 'Launch record'), ('menu', 'Menu'), ('genre', 'Genre'),
                         ('prg', 'Program (PRG)'), ('chr', 'Graphics (CHR)'), ('data', 'Data')):
            if k in f:
                rows.append('<tr><td><b>%s</b></td><td>%s</td></tr>' % (label, self.inline(f[k], True)))
        rows.append('</table>')
        return ''.join(rows)

    def table(self, lines):
        rows, cur, header = [], None, []
        caption = None
        for ln in lines[1:]:
            if ln.startswith('|}'):
                break
            if ln.startswith('|+'):
                caption = ln[2:].strip()
                continue
            if ln.startswith('|-'):
                if cur is not None:
                    rows.append(cur)
                cur = None
                continue
            if ln.startswith('!') or ln.startswith('|'):
                is_h = ln.startswith('!')
                body = ln[1:]
                cells = re.split(r'!!' if is_h else r'\|\|', body)
                if cur is None:
                    cur = []
                for c in cells:
                    m = re.match(r'\s*[a-z]+="[^"]*"(?:\s+[a-z]+="[^"]*")*\s*\|(?!\|)(.*)$', c)
                    if m:
                        c = m.group(1)
                    cur.append((is_h, c.strip()))
            elif cur:
                h, c = cur[-1]
                cur[-1] = (h, (c + '<br>' + ln.strip()).strip('<br>') if ln.strip() else c)
        if cur is not None:
            rows.append(cur)
        if not rows:
            return ''
        ncol = max(len(r) for r in rows)
        out = []
        if caption:
            out += ['**%s**' % self.inline(caption), '']

        def fmt(r):
            cells = [self.inline(c).replace('|', '\\|') for _, c in r] + [''] * (ncol - len(r))
            return '| ' + ' | '.join(cells) + ' |'
        first = rows[0]
        if all(h for h, _ in first):
            out.append(fmt(first))
            body = rows[1:]
        else:
            out.append('|' + ' |' * ncol)
            body = rows
        out.append('|' + '---|' * ncol)
        out += [fmt(r) for r in body]
        return '\n'.join(out)

    def convert(self, text):
        text = re.sub(r'<noinclude>.*?</noinclude>', '', text, flags=re.S)
        text = re.sub(r'__[A-Z]+__', '', text)
        text = self.refs(text)
        text = re.sub(r'\n?<references\s*/>\n?', '\n', text)
        text = re.sub(r'==\s*References\s*==\n+(?=\n|==|$)', '', text)
        lines = text.split('\n')
        out = []
        i = 0
        while i < len(lines):
            ln = lines[i]
            st = ln.strip()
            if st.startswith('{{Infobox game'):
                j = i + 1
                while not lines[j].strip().startswith('}}'):
                    j += 1
                out += [self.infobox('\n'.join(lines[i + 1:j])), '']
                i = j + 1
                continue
            if st.startswith('{|'):
                j = i
                while not lines[j].startswith('|}'):
                    j += 1
                out += ['', self.table(lines[i:j + 1]), '']
                i = j + 1
                continue
            if st.startswith('<gallery'):
                j = i + 1
                while '</gallery>' not in lines[j]:
                    j += 1
                out += ['', self.gallery(lines[i + 1:j]), '']
                i = j + 1
                continue
            if st.startswith('<pre>'):
                j = i
                block = [st[5:]]
                while '</pre>' not in lines[j]:
                    j += 1
                    block.append(lines[j])
                block[-1] = block[-1].replace('</pre>', '')
                out += ['```'] + [b for b in block if b.strip() or True] + ['```']
                i = j + 1
                continue
            if st.startswith('<blockquote>'):
                j = i
                buf = [st[len('<blockquote>'):]]
                while '</blockquote>' not in lines[j]:
                    j += 1
                    buf.append(lines[j])
                buf[-1] = buf[-1].replace('</blockquote>', '')
                body = ' '.join(b.strip() for b in buf if b.strip())
                out += ['> ' + self.inline(body), '']
                i = j + 1
                continue
            m = re.match(r'^\[\[File:([^|\]]+)((?:\|[^|\]]*)*)\]\]\s*$', st)
            if m:
                opts = [o for o in m.group(2).split('|') if o]
                cap = ''
                width = 256
                align = 'right'
                for o in opts:
                    if re.match(r'^\d+px$', o):
                        width = int(o[:-2])
                    elif o in ('thumb', 'frame', 'frameless', 'right', 'center', 'none'):
                        pass
                    elif o == 'left':
                        align = 'left'
                    else:
                        cap = o
                out += [self.figure(m.group(1).strip(), cap, width, align), '']
                i += 1
                continue
            m = re.match(r'^\{\{main\|([^}]+)\}\}$', st, re.I)
            if m:
                out.append('*Main article: %s*' % self.inline('[[%s]]' % m.group(1)))
                out.append('')
                i += 1
                continue
            if re.match(r'^\{\{clear\}\}$', st, re.I):
                out.append('<br clear="all">')
                i += 1
                continue
            m = re.match(r'^(=+)\s*(.*?)\s*\1$', st)
            if m:
                out.append('#' * len(m.group(1)) + ' ' + self.inline(m.group(2)))
                i += 1
                continue
            m = re.match(r'^([*#]+)\s*(.*)$', ln)
            if m and not ln.startswith('#REDIRECT'):
                depth = len(m.group(1))
                bullet = '1.' if m.group(1)[-1] == '#' else '-'
                item = m.group(2)
                # continuation lines (indented) belong to the item
                while i + 1 < len(lines) and lines[i + 1].startswith('  ') and lines[i + 1].strip():
                    i += 1
                    item += ' ' + lines[i].strip()
                out.append('  ' * (depth - 1) + bullet + ' ' + self.inline(item))
                i += 1
                continue
            out.append(self.inline(ln))
            i += 1
        body = '\n'.join(out)
        body = re.sub(r'\n{3,}', '\n\n', body).strip() + '\n'
        if self.cats:
            body += '\n---\n*Categories: %s*\n' % ', '.join(dict.fromkeys(self.cats))
        if self.notes:
            body += '\n' + '\n'.join('[^%s]: %s' % (lab, self.inline(t.strip())) for lab, t in self.notes) + '\n'
        return body


def convert(text, here, pages=None):
    """Convert wikitext for the page at `here` (path relative to wiki/, ending in .md)."""
    return Converter(here, pages if pages is not None else page_map()).convert(text)


def main():
    pages = page_map()
    for path in sys.argv[1:]:
        rel = os.path.relpath(os.path.abspath(path), WIKI)
        base = os.path.splitext(rel)[0]
        out_rel = 'README.md' if base == 'Main_Page' else base + '.md'
        md = convert(open(path, encoding='utf-8').read(), out_rel, pages)
        with open(os.path.join(WIKI, out_rel), 'w', encoding='utf-8') as f:
            f.write(md)
        print('%s -> wiki/%s' % (path, out_rel))


if __name__ == '__main__':
    main()
