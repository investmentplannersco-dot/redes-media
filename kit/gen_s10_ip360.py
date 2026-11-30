"""Semana 10 (3 al 9 de diciembre de 2026): @ip360.co. Copia del kit (page, win, foot, st); solo cambia el contenido."""
import os, sys
from playwright.sync_api import sync_playwright
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_ip360 import page, win, foot

P = {}
def qs(titulo, q1, q2, q3, pg, intro=""):
    i = f'<div class="mono" style="font-size:30px;color:var(--gris2);margin-top:40px">{intro}</div>' if intro else ""
    return page(f"""<div class="pad">{i}<h1 style="font-size:84px;margin-top:{20 if intro else 40}px">{titulo}</h1>
<div style="margin-top:50px">
<div class="q"><b>01</b>{q1}</div>
<div class="q"><b>02</b>{q2}</div>
<div class="q" style="border-bottom:2px solid #333"><b>03</b>{q3}</div></div>
{foot("Responde con el número →")}</div>""", pg=pg)
def cierre(inner, pg):
    return page(f"""<div class="pad" style="justify-content:center">{inner}
<div style="position:absolute;left:88px;right:88px;bottom:96px">{foot()}</div></div>""", pg=pg)

# I23 · Vivir poco: los beneficiarios · viernes 4 de diciembre, 19:00
P["I23_1"] = page(f"""<div class="pad"><div class="mono" style="font-size:30px;color:var(--gris2);margin-top:130px">Nos dijimos:</div><h1 style="font-size:112px;margin-top:20px">«Eso ya quedó a nombre de mi familia.»</h1>
<h1 class="oro" style="font-size:100px;margin-top:50px">¿Lo revisaste?</h1>
{foot("Desliza →")}</div>""", pg="1/3")
P["I23_2"] = qs("Responde:", "¿Sabes quién aparece como beneficiario en tus seguros?",
                "¿Lo revisaste después de casarte, separarte o tener hijos?", "¿Tu familia sabe que esos seguros existen y dónde están los papeles?", "2/3")
BENEF = '<p class="mono" style="font-size:42px;line-height:1.6"><span class="oro">C:\\&gt;</span> beneficiarios --revisar<br><br>Última revisión: nunca.<span class="cursor"></span></p>'
P["I23_3"] = cierre(win("beneficiarios.exe", BENEF) + '<h1 style="font-size:92px;margin-top:70px">Tenerlo no es <span class="oro">tenerlo al día.</span></h1>', "3/3")

# I24 · Método: los propósitos de 2027 · lunes 7 de diciembre, 20:00 (hora ajustada)
P["I24_1"] = page(f"""<div class="pad"><div class="mono" style="font-size:30px;color:var(--gris2);margin-top:130px">Nos dijimos:</div><h1 style="font-size:118px;margin-top:20px">«En 2027 sí me organizo.»</h1>
<h1 class="oro" style="font-size:100px;margin-top:50px">¿Con qué número?</h1>
{foot("Desliza →")}</div>""", pg="1/3")
P["I24_2"] = qs("Responde:", "¿Tu propósito para 2027 tiene un número?",
                "¿Tiene una fecha?", "¿Sabes qué vas a dejar de hacer para cumplirlo?", "2/3")
PROP = '<p class="mono" style="font-size:40px;line-height:1.6"><span class="oro">C:\\&gt;</span> revisar propositos_2027<br><br>«Ahorrar más»<br>número: —<br>fecha: —<br><br>Tipo: deseo.<span class="cursor"></span></p>'
P["I24_3"] = cierre(win("propositos_2027.txt", PROP) + '<h1 style="font-size:92px;margin-top:70px">Un propósito <span class="oro">no es un plan.</span></h1>', "3/3")

# I25 · Comparar: «lo mejor para mí» · miércoles 9 de diciembre, 19:00
P["I25_1"] = page(f"""<div class="pad"><div class="mono" style="font-size:30px;color:var(--gris2);margin-top:130px">Nos dijeron:</div><h1 style="font-size:112px;margin-top:20px">«Esto es lo mejor para usted.»</h1>
<h1 class="oro" style="font-size:100px;margin-top:50px">¿Comparado con qué?</h1>
{foot("Desliza →")}</div>""", pg="1/3")
P["I25_2"] = qs("Responde:", "¿Cuántas opciones viste antes de firmar?",
                "¿Sabes cuánto pagas en total, no solo por cuota?", "¿Podrías explicarlo con tus propias palabras?", "2/3")
P["I25_3"] = cierre(win("contrato.pdf", '<p style="font-size:70px;line-height:1.2;font-weight:700">Si no lo entiendes,</p><p class="oro" style="font-size:70px;line-height:1.2;font-weight:700;margin-top:24px">no lo firmes.</p>'), "3/3")

# Historias 1080x1920
def st(inner):
    return page(f'<div class="pad" style="padding:260px 96px 280px;justify-content:center">{inner}</div><div style="position:absolute;left:96px;right:96px;bottom:260px">{foot()}</div>', 1080, 1920)
P["S52"] = st('<h1 style="font-size:110px">¿Cuánto te costó 2026?</h1><h1 class="oro" style="font-size:96px;margin-top:60px">No cuánto ganaste. Cuánto gastaste.</h1>')
P["S53"] = st(win("beneficiarios.exe", BENEF) + '<h1 style="font-size:96px;margin-top:80px">¿Quién aparece <span class="oro">en tus seguros?</span></h1>')
P["S54"] = st('<h1 style="font-size:130px">Una cuota baja</h1><h1 class="oro" style="font-size:130px;margin-top:20px">no es un costo bajo.</h1>')
P["S55"] = st('<div class="mono" style="font-size:34px;color:var(--gris2)">Vivir mucho</div><h1 style="font-size:104px;margin-top:30px">¿Con qué vas a vivir los años en que ya no trabajes?</h1>')
P["S56"] = st(win("propositos_2027.txt", PROP) + '<h1 style="font-size:96px;margin-top:80px">Un propósito <span class="oro">no es un plan.</span></h1>')
P["S57"] = st('<h1 style="font-size:120px">Planear no es adivinar.</h1><h1 class="oro" style="font-size:110px;margin-top:50px">Es comparar escenarios.</h1>')
P["S58"] = st('<h1 style="font-size:116px">«Esto es lo mejor para usted.»</h1><h1 class="oro" style="font-size:120px;margin-top:50px">¿Comparado con qué?</h1>')

if __name__ == "__main__":
    only = sys.argv[1:] or list(P)
    OUT = os.environ["OUT"]; os.makedirs(OUT, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch()
        for k in only:
            w, h = (1080, 1920) if k.startswith("S") else (1080, 1350)
            pg = b.new_page(viewport={"width": w, "height": h})
            path = f"{OUT}/_{k}.html"; open(path, "w").write(P[k])
            pg.goto(f"file://{path}"); pg.wait_for_timeout(400)
            pg.screenshot(path=f"{OUT}/{k}.png"); pg.close()
        b.close()
    print("ok", len(only))
