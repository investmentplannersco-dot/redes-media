"""Historias con voz en off (ElevenLabs, voz Lina) semana 10 (3 al 9 de diciembre de 2026): H58 y H60.
Usa la misma plantilla de historias de Contraining (st) del kit."""
import os, sys
from playwright.sync_api import sync_playwright
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_contraining_personal import st

END = '<div style="height:120px"></div>'
CHIP = '<div style="margin-top:70px"><span class="chip">WhatsApp 301 727 6517</span></div>'

pieces = {}

from visual_ct import icono, sello, marca_agua, franja, calendario, precios
def kick(nombre, texto):
    return f'<div style="display:flex;gap:20px;align-items:center">{sello(nombre, 84)}<div class="kicker">{texto}</div></div>'
def deco():
    return marca_agua(900, -320, -260, .08) + franja(20) + franja(20, abajo=True)

def caja(nombre, texto):
    return f"""<div style="flex:1;background:#FFF8EA;border-radius:26px;padding:26px;display:flex;gap:18px;align-items:center">{icono(nombre, 64)}<span style="font-size:32px;line-height:1.2">{texto}</span></div>"""

# Vie 4 · laboratorios: reclutamiento y entrenamiento a la medida (voz)
pieces["H58"] = st(f"""{deco()}<div style="margin-top:auto">
{kick("lupa", "Para laboratorios")}
<h1 style="font-size:100px;margin-top:40px">¿Tu laboratorio necesita visitadores médicos para 2027?</h1>
<div style="display:flex;gap:18px;margin-top:50px">{caja("lupa", "Reclutamos visitadores médicos")}{caja("diana", "Los entrenamos a la medida")}</div>
<p style="margin-top:40px;font-size:42px">Más de 27 años formando visitadores médicos en Colombia.</p>
{CHIP}</div>{END}""")

# Dom 6 · diplomado: empezar 2027 en la visita médica (voz, con el número)
pieces["H60"] = st(f"""{deco()}<div style="margin-top:auto">
{kick("calendario", "Diplomado en Visita Médica")}
<h1 style="font-size:116px;margin-top:40px">¿Empiezas 2027 en la visita médica?</h1>
<h2 style="font-size:60px;margin-top:30px">Inicio: 18 de febrero de 2027.</h2>
<div style="display:flex;gap:18px;margin-top:44px">{caja("reloj", "120 horas en 3 meses")}{caja("pantalla", "Virtual en vivo, 7:00 a 9:00 p. m.")}</div>
{CHIP}</div>{END}""")

if __name__ == "__main__":
    only = sys.argv[1:] or list(pieces)
    OUT = os.environ["OUT"]; os.makedirs(OUT, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch()
        for k in only:
            pg = b.new_page(viewport={"width": 1080, "height": 1920})
            path = f"{OUT}/_{k}.html"
            open(path, "w").write(pieces[k])
            pg.goto(f"file://{path}"); pg.wait_for_timeout(400)
            pg.screenshot(path=f"{OUT}/{k}.png")
            pg.close()
        b.close()
    print("ok", len(only))
