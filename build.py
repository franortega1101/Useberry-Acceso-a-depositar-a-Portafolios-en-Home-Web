"""Genera una página por prototipo a partir de src/prototipo.html.
Uso: python3 build.py  (después de actualizar src/prototipo.html)"""
import json, pathlib
ROOT = pathlib.Path(__file__).parent
SRC = (ROOT / 'src' / 'prototipo.html').read_text(encoding='utf-8')
SNIPPET = '<script type="text/javascript" src="https://api.useberry.com/integrations/liveUrl/scripts/useberryScript.js"></script>'
P = json.loads((ROOT / 'prototipos.json').read_text(encoding='utf-8'))
for grupo in P:
    for it in grupo['items']:
        html = SRC.replace('<title>Racional Web · pantallas base</title>', '<title>Racional</title>', 1)
        html = html.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<meta name="robots" content="noindex, nofollow">', 1)
        boot = ('<script>/* versión fija de esta página */window.LISTO_URL="listo/";pmGo(%s);'
                'document.getElementById("pm").style.display="none";</script>\n' % json.dumps(it['id']))
        i = html.rindex('</body>')
        page = html[:i] + boot + SNIPPET + '\n' + html[i:]
        out = ROOT / it['id']
        out.mkdir(exist_ok=True)
        (out / 'index.html').write_text(page, encoding='utf-8')
        # Pantalla final real y única de esta versión: <id>/listo/
        fin = ('<script>/* pantalla final */window.ON_LISTO=true;pmGo(%s);'
               'document.getElementById("pm").style.display="none";'
               'let d={};try{d=JSON.parse(sessionStorage.getItem("listo")||"{}")}catch(e){}'
               'S={...S,ov:false,menu:null,mdl:null,kvia:d.kvia||"khipu",kdst:d.kdst||"",kamt:d.kamt||"",fpdst:d.fpdst===undefined?null:d.fpdst,dd:d.dd===undefined?S.dd:d.dd,screen:"kok"};render();'
               'history.replaceState(null,"",location.pathname);document.title=d.title||"Racional · Listo";</script>\n' % json.dumps(it['id']))
        (out / 'listo').mkdir(exist_ok=True)
        (out / 'listo' / 'index.html').write_text(html[:i] + fin + SNIPPET + '\n' + html[i:], encoding='utf-8')
        print('ok', it['id'])

# ---------- Menú (index.html) ----------
import html as H
BASE = 'https://franortega1101.github.io/Useberry-Acceso-a-depositar-a-Portafolios-en-Home-Web/'
sec = []
for g in P:
    cards = ''.join(f'''
    <article class="card">
      <a class="open" href="{it['id']}/">
        <span class="name">{H.escape(it['nombre'])}</span>
        <span class="det">{H.escape(it['detalle'])}</span>
      </a>
      <div class="link"><code>Inicio · …/{it['id']}/</code><button data-u="{BASE}{it['id']}/">Copiar link</button></div>
      <div class="link"><code>Pantalla final · …/{it['id']}/listo/</code><button data-u="{BASE}{it['id']}/listo/">Copiar link</button></div>
    </article>''' for it in g['items'])
    sec.append(f'''
  <section>
    <div class="head"><h2>{H.escape(g['grupo'])}</h2><p>{H.escape(g['desc'])}</p></div>
    <div class="grid">{cards}
    </div>
  </section>''')
INDEX = f'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>Prototipos · Acceso a depositar en Home web</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;600&display=swap" rel="stylesheet">
<style>
  *{{box-sizing:border-box}}
  html,body{{margin:0;min-height:100%}}
  body{{font-family:"DM Sans",system-ui,sans-serif;color:#111;background:#f5f5f4;min-height:100vh;padding:56px 64px}}
  h1{{font-size:28px;font-weight:600;margin:0 0 6px}}
  .sub{{font-size:15px;color:#6b7078;margin:0 0 40px}}
  section{{margin-bottom:40px}}
  .head{{display:flex;align-items:baseline;gap:12px;margin-bottom:14px;flex-wrap:wrap}}
  h2{{font-size:15px;font-weight:600;margin:0}}
  .head p{{font-size:15px;color:#6b7078;margin:0}}
  .grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(320px,1fr));gap:16px}}
  .card{{background:#fff;border:1px solid #e6e6e3;border-radius:14px;display:flex;flex-direction:column}}
  .open{{display:flex;flex-direction:column;gap:6px;padding:20px;text-decoration:none;color:inherit;flex:1}}
  .open:hover .name{{text-decoration:underline}}
  .name{{font-size:15px;font-weight:600}}
  .det{{font-size:13px;color:#6b7078}}
  .link{{display:flex;align-items:center;gap:10px;border-top:1px solid #efefec;padding:12px 20px}}
  code{{font-size:13px;color:#6b7078;flex:1;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;font-family:inherit}}
  button{{font:inherit;font-size:13px;font-weight:600;border:0;border-radius:999px;background:#111;color:#fff;padding:7px 14px;cursor:pointer;white-space:nowrap}}
  button.ok{{background:#1f8a4c}}
</style>
</head>
<body>
  <h1>Prototipos · Acceso a depositar en Home web</h1>
  <p class="sub">Datos ficticios. Cada versión tiene su propia página para usarla en Useberry.</p>
  {''.join(sec)}
  <svg role="img" aria-label="Estrella amarilla" width="96" height="96" viewBox="0 0 24 24" style="display:block;margin:0 auto"><path fill="#facc15" d="M12 2l2.94 5.96 6.58.96-4.76 4.64 1.12 6.55L12 17.02l-5.88 3.09 1.12-6.55L2.48 8.92l6.58-.96z"/></svg>
<script>
document.addEventListener('click',async e=>{{const b=e.target.closest('button[data-u]');if(!b)return;
 try{{await navigator.clipboard.writeText(b.dataset.u)}}catch(_){{const t=document.createElement('textarea');t.value=b.dataset.u;document.body.appendChild(t);t.select();document.execCommand('copy');t.remove()}}
 b.textContent='Copiado';b.classList.add('ok');setTimeout(()=>{{b.textContent='Copiar link';b.classList.remove('ok')}},1500)}});
</script>
'''+SNIPPET+'''
</body>
</html>
'''
(ROOT / 'index.html').write_text(INDEX, encoding='utf-8')
print('ok index')
