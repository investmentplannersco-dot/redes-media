"""Semana 11 (10 al 16 de diciembre de 2026): @ip360.co. Copia del kit (page, win, foot, st); solo cambia el contenido."""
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

# Ajuste de la semana: el llamado a la acción pasa de «Responde con el número» a «Envíaselo a quien lo dice».

# I26 · Vivir mal: el carro como plan B · viernes 11 de diciembre, 19:00
P["I26_1"] = page(f"""<div class="pad"><div class="mono" style="font-size:30px;color:var(--gris2);margin-top:130px">Nos dijimos:</div><h1 style="font-size:112px;margin-top:20px">«Si me pasa algo, vendo el carro.»</h1>
<h1 class="oro" style="font-size:100px;margin-top:50px">¿En cuánto tiempo?</h1>
{foot("Desliza →")}</div>""", pg="1/3")
P["I26_2"] = qs("Responde para ti:", "¿Sabes cuánto te darían hoy por él?",
                "¿Cuánto tardarías en venderlo si lo necesitas ya?", "¿De qué vivirías mientras tanto?", "2/3")
PLANB = '<p class="mono" style="font-size:40px;line-height:1.6"><span class="oro">C:\\&gt;</span> plan_b --revisar<br><br>Plan: vender el carro.<br>Tiempo: desconocido.<br>Precio: el que te ofrezcan.<span class="cursor"></span></p>'
P["I26_3"] = cierre(win("plan_b.exe", PLANB) + '<h1 style="font-size:92px;margin-top:70px">Vender a la carrera <span class="oro">no es un plan.</span></h1>', "3/3")

# I27 · Vivir mucho: los hijos como plan de retiro · lunes 14 de diciembre, 19:00
P["I27_1"] = page(f"""<div class="pad"><div class="mono" style="font-size:30px;color:var(--gris2);margin-top:130px">Nos dijimos:</div><h1 style="font-size:118px;margin-top:20px">«Mis hijos me van a ayudar.»</h1>
<h1 class="oro" style="font-size:100px;margin-top:50px">¿Ya les preguntaste?</h1>
{foot("Desliza →")}</div>""", pg="1/3")
P["I27_2"] = qs("Responde para ti:", "¿Sabes cuánto necesitarías al mes cuando dejes de trabajar?",
                "¿Tus hijos saben que cuentas con ellos?", "¿Qué pasa con sus propios planes si te ayudan?", "2/3")
RETIRO = '<p class="mono" style="font-size:40px;line-height:1.6"><span class="oro">C:\\&gt;</span> plan_retiro --ver<br><br>Ingreso: mis hijos.<br>Monto: no lo hemos hablado.<br><br>Estado: supuesto.<span class="cursor"></span></p>'
P["I27_3"] = cierre(win("retiro.txt", RETIRO) + '<h1 style="font-size:88px;margin-top:70px">Si no lo has hablado, no es un plan. <span class="oro">Es un supuesto.</span></h1>', "3/3")

# I28 · Método: las cuentas en la cabeza · miércoles 16 de diciembre, 19:00
P["I28_1"] = page(f"""<div class="pad"><div class="mono" style="font-size:30px;color:var(--gris2);margin-top:130px">Nos dijimos:</div><h1 style="font-size:108px;margin-top:20px">«Yo llevo las cuentas en la cabeza.»</h1>
<h1 class="oro" style="font-size:96px;margin-top:50px">¿Cuánto gastaste en noviembre?</h1>
{foot("Desliza →")}</div>""", pg="1/3")
P["I28_2"] = qs("Responde para ti:", "¿Podrías decir, sin mirar el banco, cuánto se fue en comida?",
                "¿Sabes cuánto gastaste en diciembre del año pasado?", "¿Alguien más en tu casa podría entender tus cuentas?", "2/3")
CUENTAS = '<p class="mono" style="font-size:40px;line-height:1.6"><span class="oro">C:\\&gt;</span> abrir cuentas_2026<br><br>Error: archivo no encontrado.<br>Ubicación: tu cabeza.<span class="cursor"></span></p>'
P["I28_3"] = cierre(win("cuentas.xls", CUENTAS) + '<h1 style="font-size:88px;margin-top:70px">Lo que no está escrito <span class="oro">no se puede comparar.</span></h1>', "3/3")

# Historias 1080x1920
def st(inner):
    return page(f'<div class="pad" style="padding:260px 96px 280px;justify-content:center">{inner}</div><div style="position:absolute;left:96px;right:96px;bottom:260px">{foot()}</div>', 1080, 1920)
P["S59"] = st('<div class="mono" style="font-size:34px;color:var(--gris2)">Vivir mal</div><h1 style="font-size:104px;margin-top:30px">Si mañana te toca pagar un imprevisto grande,</h1><h1 class="oro" style="font-size:104px;margin-top:30px">¿de dónde sale la plata?</h1>')
P["S60"] = st(win("plan_b.exe", PLANB) + '<h1 style="font-size:96px;margin-top:80px">Vender a la carrera <span class="oro">no es un plan.</span></h1>')
P["S61"] = st('<h1 style="font-size:100px">Un seguro. Una pensión. Un crédito.</h1><h1 class="oro" style="font-size:100px;margin-top:60px">¿Cuál podrías explicar en una frase?</h1>')
P["S62"] = st('<h1 style="font-size:116px">¿Tu familia sabe cuánto cuesta un mes</h1><h1 class="oro" style="font-size:116px;margin-top:20px">en tu casa?</h1>')
P["S63"] = st('<div class="mono" style="font-size:34px;color:var(--gris2)">Vivir mucho</div><h1 style="font-size:116px;margin-top:30px">«Mis hijos me van a ayudar.»</h1><h1 class="oro" style="font-size:116px;margin-top:50px">¿Ya les preguntaste?</h1>')
P["S64"] = st('<h1 style="font-size:104px">«Yo llevo las cuentas en la cabeza.»</h1><h1 class="oro" style="font-size:100px;margin-top:50px">¿Y si mañana no estás para explicarlas?</h1>')
P["S65"] = st(win("cuentas.xls", CUENTAS) + '<h1 style="font-size:92px;margin-top:80px">Lo que no está escrito <span class="oro">no se puede comparar.</span></h1>')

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
