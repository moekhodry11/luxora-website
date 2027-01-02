"""Writes the three pages from src/page.html:  python3 tools/pages.py
  index.html      the general page, which opens the visitor's own country
  eg/index.html   Egypt (Arabic text in Egyptian, from src/egypt.json)
  ae/index.html   UAE
Marks inside src/page.html:  {{b}} path to the root, {{country}}, {{other}},
  [[eg:only Egypt]]  [[ae:only the UAE]]  [[all:only the general page]]  [[eg,ae:both]]  and [[eg-:...]] inside another mark."""
import json, os, re
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
src = open(os.path.join(R, 'src', 'page.html'), encoding='utf-8').read()
egypt = json.load(open(os.path.join(R, 'src', 'egypt.json'), encoding='utf-8'))
used, same = set(), set()

def masri(m):
    t = m[1]
    if t in egypt: used.add(t); return f'<span lang="ar">{egypt[t]}</span>'
    same.add(t); return m[0]

for cc in ('all', 'eg', 'ae'):
    pick = lambda m: m[2] if cc in m[1].split(',') else ''
    h = re.sub(r'\[\[(eg|ae|all)-:(.*?)\]\]', pick, src, flags=re.S)
    h = re.sub(r'\[\[((?:eg|ae|all)(?:,(?:eg|ae|all))*):(.*?)\]\]', pick, h, flags=re.S)
    h = h.replace('{{b}}', '' if cc == 'all' else '../').replace('{{country}}', cc).replace('{{other}}', 'ae' if cc == 'eg' else 'eg')
    if cc == 'eg': h = re.sub(r'<span lang="ar">(.*?)</span>', masri, h)
    assert '[[' not in h and '{{' not in h, cc
    d = R if cc == 'all' else os.path.join(R, cc); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(h)
print('done. Egyptian texts:', len(used))
for t in sorted(set(egypt) - used): print('egypt.json has a text that is not on the page:', t)
for t in sorted(same): print('same words in Egypt:', t)
