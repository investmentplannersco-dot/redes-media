"""Semana 12 (17 al 23 de diciembre de 2026): @ip360.co. Copia del kit (page, win, foot, st); solo cambia el contenido."""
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
{foot("Envíaselo a quien lo dice →")}</div>""", pg=pg)
def cierre(inner, pg):
    return page(f"""<div class="pad" style="justify-content:center">{inner}
<div style="position:absolute;left:88px;right:88px;bottom:96px">{foot()}</div></div>""", pg=pg)

# Historias 1080x1920
def st(inner):
    return page(f'<div class="pad" style="padding:260px 96px 280px;justify-content:center">{inner}</div><div style="position:absolute;left:96px;right:96px;bottom:260px">{foot()}</div>', 1080, 1920)
def gancho(quote, pregunta_oro, pg):
    return page(f"""<div class="pad"><div class="mono" style="font-size:30px;color:var(--gris2);margin-top:130px">Nos dijimos:</div><h1 style="font-size:108px;margin-top:20px">{quote}</h1>
<h1 class="oro" style="font-size:96px;margin-top:50px">{pregunta_oro}</h1>
{foot("Guárdalo · Desliza →")}</div>""", pg=pg)
def intro(titulo, sub, pg):
    return page(f"""<div class="pad" style="justify-content:center"><div class="mono" style="font-size:30px;color:var(--gris2)">checklist.txt</div>
<h1 style="font-size:92px;margin-top:30px">{titulo}</h1><p style="margin-top:40px;font-size:44px;color:var(--gris2)">{sub}</p>
<div style="position:absolute;left:88px;right:88px;bottom:96px">{foot("Guárdalo · Desliza →")}</div></div>""", pg=pg)
def chk(items, pg):
    filas = "".join(f'<div style="display:flex;gap:34px;align-items:flex-start;border-top:2px solid #333;padding:70px 0"><div style="width:64px;height:64px;flex:none;border:5px solid var(--oro);margin-top:6px"></div><div><div class="mono oro" style="font-size:34px;font-weight:700">{n:02d}</div><div style="font-size:60px;line-height:1.18;font-weight:600;margin-top:10px">{t}</div></div></div>' for n, t in items)
    return page(f"""<div class="pad"><div style="margin-top:90px">{filas}</div><div style="border-top:2px solid #333"></div>
{foot("Marca las que puedes responder hoy")}</div>""", pg=pg)
def cta(frase, pg, guarda="Guárdalo y vuelve a responderlo en un mes."):
    return page(f"""<div class="pad" style="justify-content:center"><h1 style="font-size:84px">{frase}</h1>
<p class="mono" style="margin-top:60px;font-size:36px;line-height:1.6"><span class="oro">[1]</span> {guarda}<br><span class="oro">[2]</span> Envíaselo a quien lo dice.</p>
<h1 style="font-size:60px;margin-top:70px">Por eso, esto lo planeo con <span class="oro">IP360.</span></h1>
<div style="position:absolute;left:88px;right:88px;bottom:96px">{foot()}</div></div>""", pg=pg)


def plantilla(lineas, pg, titulo=""):
    t = f'<h1 style="font-size:64px;margin-top:40px">{titulo}</h1>' if titulo else ""
    filas = "".join(f'<div style="border-top:2px solid #333;padding:70px 0"><div class="mono oro" style="font-size:34px;font-weight:700">{n:02d}</div><div style="font-size:64px;font-weight:600;margin-top:12px">{l}</div><div class="mono" style="font-size:56px;color:var(--gris2);margin-top:30px">$ ____________</div></div>' for n, l in lineas)
    return page(f"""<div class="pad">{t}<div style="margin-top:90px">{filas}</div><div style="border-top:2px solid #333"></div>{foot("Guárdalo y llénalo antes de gastarla")}</div>""", pg=pg)
# ---------- Semana 12 ----------
# Propuesta aplicada (P1): el llamado a enviar sube a la portada de cada guía, además del cierre.
def gancho2(quote, pregunta_oro, envia, pg):
    return page(f"""<div class="pad"><div class="mono" style="font-size:30px;color:var(--gris2);margin-top:110px">Nos dijimos:</div><h1 style="font-size:104px;margin-top:20px">{quote}</h1>
<h1 class="oro" style="font-size:92px;margin-top:44px">{pregunta_oro}</h1>
<p class="mono" style="margin-top:56px;font-size:32px;line-height:1.5;color:var(--gris2)"><span class="oro">&gt;</span> Envíaselo a {envia}</p>
{foot("Guárdalo · Desliza →")}</div>""", pg=pg)

# I29 · Método: la prima antes de gastarla · viernes 18 de diciembre, 19:00 (plantilla)
PRIMA = '<p class="mono" style="font-size:40px;line-height:1.6"><span class="oro">C:\\&gt;</span> abrir prima.xls<br><br>Prima: $____<br>Destino: ya veremos.<br>Estado: sin plan.<span class="cursor"></span></p>'
P["I29_1"] = gancho2("«La prima es para darme un gusto.»", "¿De cuánto?", "quien ya se la gastó en la cabeza.", "1/7")
P["I29_2"] = intro("Antes de gastarla, llena estas 6 líneas.", "Guárdalo. Es tu plantilla para la prima.", "2/7")
P["I29_3"] = plantilla([(1, "La prima que recibes"), (2, "Lo que pagas primero de deudas")], "3/7")
P["I29_4"] = plantilla([(3, "Gastos de enero que ya sabes que vienen"), (4, "Lo que separas para imprevistos")], "4/7")
P["I29_5"] = plantilla([(5, "Lo que separas para el largo plazo"), (6, "El gusto, con número")], "5/7")
P["I29_6"] = cierre(win("prima.xls", PRIMA) + '<h1 style="font-size:88px;margin-top:70px">Darte un gusto no es el problema. <span class="oro">No saber de cuánto, sí.</span></h1>', "6/7")
P["I29_7"] = cta("Ahorrar no es planear. Planear es decidir antes de gastar.", "7/7", "Guárdalo y llénalo antes de gastarla.")

# I30 · Vivir poco: el seguro de la empresa · lunes 21 de diciembre, 19:00 (checklist)
Q30 = ["¿Sabes por cuánto es?", "¿Sabes quién aparece como beneficiario?",
       "¿Qué pasa con ese seguro si cambias de empresa?", "¿Para cuántos meses de gastos de tu casa alcanzaría?",
       "¿Tu familia sabe que existe?", "¿Cuándo leíste las condiciones por última vez?"]
SEGURO = '<p class="mono" style="font-size:40px;line-height:1.6"><span class="oro">C:\\&gt;</span> ver seguro_vida<br><br>Origen: la empresa.<br>Valor: no sé.<br>Si cambio de empresa: no sé.<span class="cursor"></span></p>'
P["I30_1"] = gancho2("«Mi seguro de vida me lo da la empresa.»", "¿Y si cambias de empresa?", "quien dice esto.", "1/7")
P["I30_2"] = intro("6 preguntas sobre el seguro que te da la empresa.", "Si no puedes responderlas, lo tienes. Pero no lo conoces.", "2/7")
P["I30_3"] = chk([(1, Q30[0]), (2, Q30[1])], "3/7")
P["I30_4"] = chk([(3, Q30[2]), (4, Q30[3])], "4/7")
P["I30_5"] = chk([(5, Q30[4]), (6, Q30[5])], "5/7")
P["I30_6"] = cierre(win("seguro_vida.txt", SEGURO) + '<h1 style="font-size:88px;margin-top:70px">Tenerlo no es conocerlo. <span class="oro">Y lo que no conoces no se puede planear.</span></h1>', "6/7")
P["I30_7"] = cta("Vivir poco también se planea.", "7/7")

# I31 · Método: el cierre del año · miércoles 23 de diciembre, 19:00 (checklist)
Q31 = ["¿Cuánto entró en 2026?", "¿Cuánto debes hoy?",
       "¿Qué gasto se repitió sin que lo planearas?", "¿Tienes guardados los soportes de tu declaración?",
       "¿Qué cambió en tu casa este año?", "¿Qué decidiste en enero que no cumpliste?"]
CIERRE = '<p class="mono" style="font-size:40px;line-height:1.6"><span class="oro">C:\\&gt;</span> nuevo_2027 --desde_cero<br><br>Error: 2026 sigue abierto.<br>Pendiente: cerrar cuentas.<span class="cursor"></span></p>'
P["I31_1"] = gancho2("«En enero arranco de cero.»", "¿Y lo que quedó de 2026?", "quien ya hizo propósitos sin números.", "1/7")
P["I31_2"] = intro("6 preguntas para cerrar 2026 antes de abrir 2027.", "Respóndelas por escrito, con números.", "2/7")
P["I31_3"] = chk([(1, Q31[0]), (2, Q31[1])], "3/7")
P["I31_4"] = chk([(3, Q31[2]), (4, Q31[3])], "4/7")
P["I31_5"] = chk([(5, Q31[4]), (6, Q31[5])], "5/7")
P["I31_6"] = cierre(win("nuevo_2027.exe", CIERRE) + '<h1 style="font-size:88px;margin-top:70px">No se arranca de cero. <span class="oro">Se arranca de donde quedaste.</span></h1>', "6/7")
P["I31_7"] = cta("Un propósito sin números no es un plan.", "7/7", "Guárdalo y respóndelo antes del 31.")

# Historias 1080x1920 (12:00)
P["S66"] = st('<div class="mono" style="font-size:34px;color:var(--gris2)">Esta semana llega la prima</div><h1 style="font-size:110px;margin-top:30px">¿Ya sabes cuánto se va a quedar</h1><h1 class="oro" style="font-size:110px;margin-top:20px">y cuánto se va a ir?</h1>')
P["S67"] = st(win("prima.xls", PRIMA) + '<h1 style="font-size:92px;margin-top:80px">Lo que no tiene número <span class="oro">se diluye.</span></h1>')
P["S68"] = st('<h1 style="font-size:116px">¿Cuánto te costó diciembre</h1><h1 class="oro" style="font-size:116px;margin-top:20px">del año pasado?</h1>')
P["S69"] = st('<h1 style="font-size:130px">Ahorrar</h1><h1 class="oro" style="font-size:130px;margin-top:10px">no es planear.</h1><p style="margin-top:60px;font-size:52px;line-height:1.35;color:var(--gris2)">Ahorrar es guardar. Planear es saber para qué.</p>')
P["S70"] = st('<div class="mono" style="font-size:34px;color:var(--gris2)">Vivir poco</div><h1 style="font-size:104px;margin-top:30px">«Mi seguro de vida me lo da la empresa.»</h1><h1 class="oro" style="font-size:104px;margin-top:50px">¿Y si cambias de empresa?</h1>')
P["S71"] = st(win("seguro_vida.txt", SEGURO) + '<h1 style="font-size:96px;margin-top:80px">Tenerlo <span class="oro">no es conocerlo.</span></h1>')
P["S72"] = st('<h1 style="font-size:116px">«En enero arranco de cero.»</h1><h1 class="oro" style="font-size:104px;margin-top:50px">¿Y lo que quedó de 2026?</h1>')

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
