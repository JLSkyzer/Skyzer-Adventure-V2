"""Aperçu avec le VRAI code du livre : canvas.js, canvas.css, frame.js et kit.js sortis du jar du mod,
exécutés par Edge sans fenêtre. Mesure les titres coupés et les chevauchements tels que le navigateur les calcule.

Hypothèse : fenêtre de jeu 960 x 540 en pixels d'interface (1920 x 1080, échelle 2), soit une carte de
452 x 480. Les icônes sont les textures d'objet brutes : les blocs en 3D ne sont pas reproduits.
"""
import base64, glob, html, json, os, re, shutil, subprocess, tempfile, zipfile

import pack

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'apercu')
EDGE = r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
VIEW = (452, 480)
CODE = ('kit/frame.css', 'chronicles/canvas.css', 'kit/kit.js', 'kit/frame.js', 'chronicles/canvas.js')


def mod_code():
    jar = [p for p in glob.glob(os.path.join(pack.ROOT, 'mods', 'skyzer_beyond-*.jar'))
           if re.search(r'skyzer_beyond-[\d.]+\.jar$', p)][0]
    with zipfile.ZipFile(jar) as z:
        return {n: z.read(f'assets/skyzer_beyond/html/{n}').decode('utf-8') for n in CODE}


def icons(items):
    wanted, found = set(items), {}
    for jar in pack.jars():
        if not isinstance(jar, str):
            continue
        with zipfile.ZipFile(jar) as z:
            names = set(z.namelist())
            for item in wanted - set(found):
                ns, name = item.split(':')
                for kind in ('item', 'block'):
                    path = f'assets/{ns}/textures/{kind}/{name}.png'
                    if path in names:
                        found[item] = 'data:image/png;base64,' + base64.b64encode(z.read(path)).decode()
                        break
    return found


def page(code, chapter, data, w, h):
    style = code['kit/frame.css'] + code['chronicles/canvas.css']
    scripts = ''.join(f'<script>{code[n]}</script>' for n in CODE if n.endswith('.js'))
    return f'''<!doctype html><meta charset="utf-8"><style>{style}
body{{background:#0b0f1a}} #c{{position:relative;width:{w}px;height:{h}px}}</style>
<div id="c" class="cv"></div><pre id="r" style="display:none"></pre>{scripts}<script>
Frame.t = k => k;
Carte.draw(document.getElementById('c'), {json.dumps(data)});
const box = e => e.getBoundingClientRect(), hit = (a, b) => a.left < b.right - 2 && b.left < a.right - 2 && a.top < b.bottom - 2 && b.top < a.bottom - 2;
const nodes = [...document.querySelectorAll('.cv-n')].map(n => ({{ name: n.getAttribute('aria-label'), node: box(n), l: n.querySelector('.cv-l') }}));
const out = [];
nodes.forEach((a, i) => {{
  if (!a.l) {{ return; }}
  if (a.l.scrollHeight > a.l.clientHeight + 2) {{ out.push('titre coupé : ' + a.name); }}
  const r = box(a.l), text = {{ left: r.left, right: r.right, top: r.top, bottom: r.bottom }};
  nodes.forEach((b, j) => {{ if (i !== j && hit(text, b.node)) {{ out.push('titre « ' + a.name + ' » sur la quête « ' + b.name + ' »'); }} }});
}});
document.getElementById('r').textContent = JSON.stringify(out);
</script>'''


def edge(args, path):
    profile = os.path.join(tempfile.gettempdir(), f'skz_apercu_edge_{os.getpid()}')
    return subprocess.run([EDGE, '--headless=new', '--disable-gpu', '--hide-scrollbars', f'--user-data-dir={profile}',
                           '--virtual-time-budget=3000', *args, 'file:///' + path.replace('\\', '/')],
                          capture_output=True, timeout=90).stdout.decode('utf-8', 'replace')


def run(chapters, tiers, shots=True):
    """Renvoie les défauts vus par le navigateur ; écrit apercu/<chapitre>.png."""
    os.makedirs(OUT, exist_ok=True)
    code = mod_code()
    art = icons(q['icon'] for c in chapters for q in c['quests'])
    problems = []
    for c in chapters:
        ids = {q['id'] for q in c['quests']}
        quests, links = {}, []
        for q in c['quests']:
            _, _, shape, size = tiers[q['tier']]
            quests[q['id']] = {'x': q['x'], 'y': q['y'], 'size': size, 'shape': shape, 'title': q['title'][0],
                               'status': 'available', 'part': 0,
                               'icon': {'icon': art[q['icon']]} if q['icon'] in art else None}
            links += [{'from': a, 'to': q['id'], 'any': q['any']} for a in q['after'] if a in ids]
        data = {'id': c['id'], 'quests': quests, 'order': list(quests), 'links': links, 'on': {}}
        path = os.path.join(OUT, c['id'] + '.html')
        with open(path, 'w', encoding='utf-8') as f:
            f.write(page(code, c, data, *VIEW))
        dom = edge(['--dump-dom'], path)
        m = re.search(r'<pre id="r"[^>]*>(.*?)</pre>', dom, re.S)
        if not m or not m[1]:
            raise SystemExit(f"aperçu {c['id']} : le navigateur n'a rien mesuré")
        problems += [f"{c['id']} : {p}" for p in json.loads(html.unescape(m[1]))]
        if shots:
            xs, ys = [q['x'] for q in c['quests']], [q['y'] for q in c['quests']]
            w, h = int((max(xs) - min(xs)) * 56 + 220), int((max(ys) - min(ys)) * 56 + 260)
            with open(path, 'w', encoding='utf-8') as f:
                f.write(page(code, c, data, w, h))
            edge([f'--window-size={max(w, 500)},{h + 100}', f'--screenshot={os.path.join(OUT, c["id"] + ".png")}'], path)
        os.remove(path)
    shutil.rmtree(os.path.join(tempfile.gettempdir(), f'skz_apercu_edge_{os.getpid()}'),
                  ignore_errors=True)
    return problems
