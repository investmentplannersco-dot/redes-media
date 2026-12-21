"""Semana 13 (21 al 30 de diciembre de 2026): @ip360.co.
Reutiliza las plantillas y las piezas no publicadas de la semana 12 (gen_s12_ip360); aquí solo está lo nuevo."""
import os, sys
from playwright.sync_api import sync_playwright
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_ip360 import page, win, foot
import gen_s12_ip360 as s12
from gen_s12_ip360 import st, cierre, intro, chk, cta, plantilla, gancho2

# De la semana 12, sin publicar. No se usan I30, S70 y S71 (repiten «Tengo seguro por la empresa», 9 de noviembre) ni S66 (ya pasó).
P = {k: s12.P[k] for k in [f"I29_{i}" for i in range(1, 8)] + [f"I31_{i}" for i in range(1, 8)] + ["S67", "S68", "S69", "S72"]}
def cmd(linea, cuerpo):
    return f'<p class="mono" style="font-size:40px;line-height:1.6"><span class="oro">C:\\&gt;</span> {linea}<br><br>{cuerpo}<span class="cursor"></span></p>'

# I32 · Método: hablar de plata en familia · viernes 25 de diciembre, 19:00 (checklist)
Q32 = ["¿Alguien más en tu casa sabe cuánto entra y cuánto sale?", "¿Saben qué deudas hay y a nombre de quién?",
       "¿Saben dónde están los papeles importantes?", "¿Han hablado de qué harían si falta un ingreso?",
       "¿Qué gasto grande de 2027 deberían decidir juntos?", "¿Quién empieza la conversación?"]
P["I32_1"] = gancho2("«En mi casa de eso no se habla.»", "¿Y si un día toca?", "quien está hoy en esa mesa.", "1/7")
P["I32_2"] = intro("6 preguntas para hablar de plata en familia.", "No hay que resolverlas hoy. Hay que empezar por una.", "2/7")
P["I32_3"] = chk([(1, Q32[0]), (2, Q32[1])], "3/7")
P["I32_4"] = chk([(3, Q32[2]), (4, Q32[3])], "4/7")
P["I32_5"] = chk([(5, Q32[4]), (6, Q32[5])], "5/7")
P["I32_6"] = cierre(win("familia.chat", cmd("buscar «plata»", "0 mensajes encontrados.<br>Memes: muchos.")) + '<h1 style="font-size:88px;margin-top:70px">Lo que no se habla <span class="oro">lo decide la urgencia.</span></h1>', "6/7")
P["I32_7"] = cta("Un plan que solo conoces tú es medio plan.", "7/7", "Guárdalo para la próxima conversación en casa.")

# I33 · Día de los Inocentes: 6 frases que nos creímos · lunes 28 de diciembre, 19:00 (recopilación)
def pares(items, pg):
    filas = "".join(f'<div style="border-top:2px solid #333;padding:64px 0"><div class="mono oro" style="font-size:34px;font-weight:700">{n:02d}</div><div style="font-size:64px;line-height:1.15;font-weight:600;margin-top:12px">{f}</div><div class="oro" style="font-size:56px;line-height:1.15;font-weight:600;margin-top:24px">{q}</div></div>' for n, f, q in items)
    return page(f"""<div class="pad"><div style="margin-top:90px">{filas}</div><div style="border-top:2px solid #333"></div>{foot("¿Cuántas te creíste?")}</div>""", pg=pg)
P["I33_1"] = page(f"""<div class="pad"><div class="mono" style="font-size:30px;color:var(--gris2);margin-top:110px">28 de diciembre</div><h1 style="font-size:120px;margin-top:20px">Inocente.</h1>
<h1 class="oro" style="font-size:88px;margin-top:44px">6 frases de plata que nos creímos este año.</h1>
<p class="mono" style="margin-top:56px;font-size:32px;line-height:1.5;color:var(--gris2)"><span class="oro">&gt;</span> Envíaselo a quien se creyó más de tres.</p>
{foot("Guárdalo · Desliza →")}</div>""", pg="1/7")
P["I33_2"] = intro("Cada frase trae la pregunta que faltó hacer.", "Cuenta cuántas te creíste.", "2/7").replace("checklist.txt", "inocentes_2026.txt")
P["I33_3"] = pares([(1, "«La pensión llega sola.»", "¿Cuántas semanas llevas?"), (2, "«Eso lo ve el contador.»", "¿Y quién lo planea?")], "3/7")
P["I33_4"] = pares([(3, "«Firme aquí, es puro trámite.»", "¿Qué dice lo que firmas?"), (4, "«Para eso tengo EPS.»", "¿Y lo que no cubre?")], "4/7")
P["I33_5"] = pares([(5, "«La cuota es bajita.»", "¿Y el total?"), (6, "«En enero me organizo.»", "¿Con qué número?")], "5/7")
INOC = cmd("firmar --sin_leer", "Advertencia: no entendiste nada.<br>¿Continuar? [S/N]: ")
P["I33_6"] = cierre(win("inocente.exe", INOC) + '<h1 style="font-size:88px;margin-top:70px">Si no lo entiendes, <span class="oro">no lo firmes.</span></h1>', "6/7")
P["I33_7"] = cta("Preguntar no es desconfiar. Es planear.", "7/7", "Guárdalo para la próxima vez que te digan una.").replace("Envíaselo a quien lo dice.", "Envíaselo a quien se creyó más de tres.")

# I34 · Método: el aumento de enero · miércoles 30 de diciembre, 19:00 (plantilla)
def pl(lineas, pg):
    return plantilla(lineas, pg).replace("Guárdalo y llénalo antes de gastarla", "Guárdalo y llénalo antes de enero")
SUB = cmd("abrir aumento.xls", "Aumento: $____<br>Destino: el que salga.<br>Estado: ya se fue.")
P["I34_1"] = gancho2("«En enero me suben el sueldo.»", "¿Ya sabes a dónde se va a ir?", "quien ya lo tiene gastado.", "1/7")
P["I34_2"] = intro("Antes de que llegue el aumento, llena estas 6 líneas.", "Guárdalo. Es tu plantilla para enero.", "2/7").replace("checklist.txt", "plantilla.txt")
P["I34_3"] = pl([(1, "Lo que recibes hoy al mes"), (2, "Lo que vas a recibir en enero")], "3/7")
P["I34_4"] = pl([(3, "La diferencia"), (4, "Los gastos que también suben")], "4/7")
P["I34_5"] = pl([(5, "Lo que separas para el largo plazo"), (6, "Lo que queda, con destino")], "5/7")
P["I34_6"] = cierre(win("aumento.xls", SUB) + '<h1 style="font-size:88px;margin-top:70px">Ganar más no es planear. <span class="oro">Decidir a dónde va, sí.</span></h1>', "6/7")
P["I34_7"] = cta("Un aumento sin destino se vuelve gasto.", "7/7", "Guárdalo y llénalo antes de tu primer pago de 2027.").replace("Envíaselo a quien lo dice.", "Envíaselo a quien ya lo tiene gastado.")

# Historias nuevas (12:00)
P["S73"] = st('<h1 style="font-size:116px">Hoy no toca hablar de plata.</h1><h1 class="oro" style="font-size:116px;margin-top:50px">Feliz Navidad.</h1><p class="mono" style="margin-top:60px;font-size:36px;color:var(--gris2)">Mañana sí.</p>')
P["S74"] = st('<h1 style="font-size:112px">«En mi casa de eso no se habla.»</h1><h1 class="oro" style="font-size:112px;margin-top:50px">¿Y si un día toca?</h1>')
P["S75"] = st('<div class="mono" style="font-size:34px;color:var(--gris2)">28 de diciembre</div><h1 style="font-size:112px;margin-top:30px">«La pensión llega sola.»</h1><h1 class="oro" style="font-size:140px;margin-top:50px">Inocente.</h1>')
P["S76"] = st(win("inocente.exe", INOC) + '<h1 style="font-size:100px;margin-top:80px">Si no lo entiendes, <span class="oro">no lo firmes.</span></h1>')
P["S77"] = st('<h1 style="font-size:112px">«En enero me suben el sueldo.»</h1><h1 class="oro" style="font-size:104px;margin-top:50px">¿Ya sabes a dónde se va a ir?</h1>')

# Corrección de ortografía y redacción (21 de diciembre): el punto no va dentro de las comillas de cierre.
CORR = [
    ("I29_2", "checklist.txt", "plantilla.txt"),
    ("I29_3", "Lo que pagas primero de deudas", "Las deudas que pagas primero"),
    ("I29_3", "antes de gastarla", "antes de gastar la prima"),
    ("I29_4", "antes de gastarla", "antes de gastar la prima"),
    ("I29_5", "antes de gastarla", "antes de gastar la prima"),
    ("I29_7", "antes de gastarla", "antes de gastar la prima"),
    ("I31_5", "¿Qué decidiste en enero que no cumpliste?", "¿Qué decidiste en enero y no cumpliste?"),
    ("I33_1", "6 frases de plata que", "6 frases sobre la plata que"),
    ("I33_7", "que te digan una.", "que te digan una de estas."),
]
def corregir(d, corr):
    for k, a, b in corr:
        assert a in d[k], (k, a)
        d[k] = d[k].replace(a, b)
    for k in d:
        d[k] = d[k].replace(".»", "»")
corregir(P, CORR)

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
