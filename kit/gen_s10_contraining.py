"""Semana 10 (3 al 9 de diciembre de 2026): LinkedIn de Joaquín y @contrainingfarma.
Copia del kit: usa las plantillas ct(), st() y pr() de gen_contraining_personal; solo cambia el contenido."""
import os, sys
from playwright.sync_api import sync_playwright
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_contraining_personal import ct, st, pr, FOOT, ISO, LOGO_H, A

END = '<div style="height:120px"></div>'
CHIP = '<div style="margin-top:70px"><span class="chip">WhatsApp 301 727 6517</span></div>'
pieces = {}

# ---------- LinkedIn (infografías con datos, sin retrato) ----------
def info(title, sub, cuerpo, fuente, who, accent, logo="", tsize=84):
    lg = f'<img src="{logo}" style="height:72px">' if logo else ""
    return pr(f"""<div class="pad"><div class="name">Joaquín Piña Labastida</div>
<h1 style="font-size:{tsize}px;margin-top:56px">{title}</h1>
<p style="margin-top:22px;font-size:34px;color:var(--piedra)">{sub}</p>
<div style="width:90px;height:6px;background:{accent};margin-top:30px"></div>
{cuerpo}
<div class="foot" style="padding-top:20px"><div class="who">{who}<span style="font-size:21px;max-width:760px">{fuente}</span></div>{lg}</div></div>""")

def barra(pct, etiqueta, color):
    txt = (f"{pct:.1f}".replace(".", ",") + " %").replace(",0 %", " %")
    return f"""<div style="margin-top:30px"><div style="display:flex;justify-content:space-between;align-items:baseline">
<span style="font-size:30px;font-weight:600">{etiqueta}</span><span style="font-family:FR;font-size:48px;font-weight:600">{txt}</span></div>
<div style="height:30px;background:#E4DED4;margin-top:8px"><div style="height:30px;width:{pct}%;background:{color}"></div></div></div>"""

def fila(signo, color, caso, efecto):
    return f"""<div style="display:flex;align-items:center;gap:34px;border-top:2px solid #DDD7CE;padding:30px 0">
<div style="width:92px;height:92px;flex:none;background:{color};color:#fff;font-family:FR;font-size:64px;display:flex;align-items:center;justify-content:center">{signo}</div>
<div><div style="font-size:34px;font-weight:700;line-height:1.2">{caso}</div><div style="font-size:30px;color:var(--piedra);margin-top:6px">{efecto}</div></div></div>"""

def columna(pct, anio, color):
    return f"""<div style="flex:1;display:flex;flex-direction:column;justify-content:flex-end;align-items:center;height:400px">
<div style="font-family:FR;font-size:84px;font-weight:600">{pct} %</div>
<div style="width:230px;height:{pct*4.4:.0f}px;flex:none;background:{color};margin-top:12px"></div>
<div style="font-size:32px;font-weight:600;margin-top:14px">{anio}</div></div>"""




def barra2(pct, etiqueta, color):
    return barra(pct, etiqueta, color).replace('margin-top:30px','margin-top:16px').replace('height:30px','height:22px')
def num(n, etiqueta, color, size=150):
    return f"""<div style="margin-top:34px;display:flex;align-items:baseline;gap:26px"><span style="font-family:FR;font-size:{size}px;font-weight:600;line-height:.9;color:{color}">{n}</span>
<span style="font-size:32px;font-weight:600;line-height:1.25;max-width:470px">{etiqueta}</span></div>"""
def puntos(v, etiqueta, color):
    return f"""<div style="margin-top:26px"><div style="display:flex;justify-content:space-between;align-items:baseline">
<span style="font-size:29px;font-weight:600">{etiqueta}</span><span style="font-family:FR;font-size:44px;font-weight:600">{str(v).replace(".", ",")} / 100</span></div>
<div style="height:26px;background:#E4DED4;margin-top:8px"><div style="height:26px;width:{v}%;background:{color}"></div></div></div>"""


def cuenta(n, txt, etiqueta, color, maxn):
    return f"""<div style="margin-top:28px"><div style="display:flex;justify-content:space-between;align-items:baseline">
<span style="font-size:30px;font-weight:600">{etiqueta}</span><span style="font-family:FR;font-size:48px;font-weight:600">{txt}</span></div>
<div style="height:30px;background:#E4DED4;margin-top:8px"><div style="height:30px;width:{n/maxn*100:.1f}%;background:{color}"></div></div></div>"""

# Ajuste de la semana: las tres infografías de LinkedIn usan datos de Colombia.
pieces["L24"] = info("¿Quieren liderar?", "Generación Z y millennials en Colombia, 2026",
    """<p style="margin-top:34px;font-size:30px;font-weight:700">Les interesa asumir un rol de liderazgo en algún momento:</p>"""
    + barra(90, "Generación Z", "var(--carbon)") + barra(81, "Millennials", "var(--piedra)")
    + """<p style="margin-top:34px;font-size:30px;font-weight:700">Lo tienen como su principal objetivo profesional:</p>
<p style="margin-top:8px;font-size:30px;line-height:1.4">Generación Z: <b>3 %</b> · Millennials: <b>7 %</b></p>
<p style="margin-top:14px;font-size:30px;line-height:1.4">Se sienten estresados todo o la mayor parte del tiempo: Generación Z <b>30 %</b> · Millennials <b>18 %</b></p>
<p style="margin-top:24px;font-family:FR;font-size:44px;font-weight:600;line-height:1.15">Les interesa liderar. Pocos lo ponen de primero.</p>""",
    "Fuente: Deloitte, Encuesta Global 2026 sobre la Generación Z y los Millennials, perfil Colombia (405 personas: 300 de la generación Z y 105 millennials). Datos de Colombia.",
    "Joaquín Piña · Coach ontológico ICF", "var(--carbon)", tsize=96)

pieces["L25"] = info("¿A quién visita<br>su equipo?", "Médicos registrados en Colombia, por nivel de formación",
    cuenta(85517, "85.517", "Médicos generales", "var(--sea)", 85517)
    + cuenta(39665, "39.665", "Especialistas", "var(--sea)", 85517)
    + cuenta(9479, "9.479", "Subespecialistas", "var(--sea)", 85517)
    + """<p style="margin-top:34px;font-size:30px;line-height:1.4">Total: <b>134.661</b>. De cada 100, unos <b>64</b> son médicos generales, <b>29</b> especialistas y <b>7</b> subespecialistas.</p>
<p style="margin-top:22px;font-family:FR;font-size:44px;font-weight:600;line-height:1.15">No es la misma conversación con cada uno.</p>""",
    "Fuente: ReTHUS – SISPRO, citado por Consultorsalud (5 de junio de 2026). Datos de Colombia; la fecha de corte no está publicada.",
    "Joaquín Piña · Contraining", "var(--sea)", f"{A}/iso_ct.png", tsize=96)

pieces["L26"] = info("¿Su seguro de vida<br>protege a su familia?", "Personas aseguradas en Colombia, según Fasecolda",
    cuenta(17, "17 millones", "Accidentes personales", "var(--piedra)", 17)
    + cuenta(15, "15 millones", "Vida grupo deudores", "var(--piedra)", 17)
    + cuenta(1.4, "1,4 millones", "Vida individual", "#D4AF37", 17)
    + """<p style="margin-top:34px;font-size:30px;line-height:1.35;font-weight:600">El seguro de vida deudores cubre el saldo de un crédito. El de vida individual lo toma la persona.</p>
<p style="margin-top:20px;font-size:30px;line-height:1.35">En 2025, el sector asegurador representó el 3,29 % del PIB; el gasto por persona fue de $1.150.691.</p>
<p style="margin-top:20px;font-family:FR;font-size:44px;font-weight:600;line-height:1.15">Tener un seguro no es saber a quién protege.</p>""",
    "Fuente: Fasecolda, comunicado del 23 de febrero de 2026 (cifras 2025), con datos de la SFC (RIF 2024) e indicadores de Fasecolda. Datos de Colombia.",
    "Joaquín Piña · IP360", "#D4AF37", tsize=84)

# ---------- @contrainingfarma publicaciones (orden alterno del PLAYBOOK: diplomado el jueves, laboratorios el martes) ----------
from visual_ct import icono, sello, tarjeta, marca_agua, circulo, franja, calendario, precios

# P16 · Diplomado: tu 2027 en la visita médica · jueves 3 de diciembre, 18:00
pieces["P16_1"] = ct(f"""{marca_agua(820, -260, -240)}{franja(24)}<div class="pad">{LOGO_H}
<div style="margin-top:120px;display:flex;gap:22px;align-items:center">{sello("calendario", 96)}<div class="kicker">Diplomado en Visita Médica</div></div>
<h1 style="font-size:120px;margin-top:40px">¿Empiezas 2027 en la visita médica?</h1>
<div class="bar" style="margin-top:56px"></div>
<h2 style="font-size:62px;margin-top:40px">Inicio: 18 de febrero de 2027.</h2>
{FOOT}</div>""", page="1/3")
def hito(nombre, cuando, que, color="#FFF8EA"):
    return f"""<div style="display:flex;gap:30px;align-items:center;background:{color};border-radius:30px;padding:28px 32px;margin-top:22px">
{sello(nombre, 110)}<div><div style="font-family:LS;font-weight:700;font-size:40px;color:var(--sea);line-height:1.05">{cuando}</div>
<div style="font-size:31px;line-height:1.3;margin-top:6px">{que}</div></div></div>"""
pieces["P16_2"] = ct(f"""{franja(24)}<div class="pad">{ISO}
<h1 style="font-size:84px;margin-top:44px">Así es el camino</h1>
<div style="margin-top:20px">
{hito("calendario", "18 de febrero de 2027", "Inicio de clases.")}
{hito("pantalla", "Lunes a viernes, 7:00 a 9:00 p. m.", "Clases virtuales en vivo.")}
{hito("reloj", "120 horas en 3 meses", "Teoría farmacéutica y entrenamiento comercial.")}
{hito("maletin", "Acompañamiento", "para la inserción laboral.")}
</div>{FOOT}</div>""", page="2/3")
pieces["P16_3"] = ct(f"""{marca_agua(700, -240, -220)}<div class="pad">{ISO}
<div style="margin-top:70px;font-size:38px">Inversión desde el 1 de diciembre de 2026</div>
<div class="n" style="font-size:150px;line-height:1;margin-top:10px">$3.110.000</div>
<div style="margin-top:44px;background:var(--peach);padding:30px 34px;border-radius:26px;display:flex;gap:24px;align-items:center">{icono("etiqueta", 70)}
<span style="font-size:38px;line-height:1.3"><b style="font-family:LS">12 % de descuento</b> para referidos de egresados y por pronto pago.</span></div>
{tarjeta("docente", "Docentes", "con experiencia en la industria farmacéutica.")}
<p style="margin-top:44px;font-size:40px">Escríbenos para inscribirte.</p>
<div style="margin-top:auto;display:flex;gap:18px;align-items:center">{icono("chat", 64)}<span class="chip">WhatsApp 301 727 6517 · contraining.co</span></div>
</div>""", page="3/3")

# P17 · Laboratorios: el primer ciclo de 2027 · martes 8 de diciembre, 18:00
pieces["P17_1"] = ct(f"""{marca_agua(820, -260, -240)}{franja(24)}<div class="pad">{LOGO_H}
<div style="margin-top:120px;display:flex;gap:22px;align-items:center">{sello("equipo", 96)}<div class="kicker">Para laboratorios</div></div>
<h1 style="font-size:108px;margin-top:40px">¿Tu fuerza de ventas llega completa al primer ciclo de 2027?</h1>
<div class="bar" style="margin-top:50px"></div>
<h2 style="font-size:56px;margin-top:36px">Las vacantes y el entrenamiento se planean antes de enero.</h2>
{FOOT}</div>""", page="1/3")
pieces["P17_2"] = ct(f"""{franja(24)}<div class="pad">{ISO}
<h1 style="font-size:88px;margin-top:50px">Lo que hacemos por tu laboratorio</h1>
<div style="margin-top:30px">
{tarjeta("lupa", "Reclutamiento", "de visitadores médicos.")}
{tarjeta("diana", "Entrenamiento a la medida", "de tu fuerza de ventas.")}
{tarjeta("calendario", "Coordinación", "de programas de formación.")}
</div>{FOOT}</div>""", page="2/3")
def dato(valor, rotulo):
    return f"""<div style="flex:1;background:#FFF8EA;border-radius:28px;padding:34px 30px;border-top:12px solid var(--apr)">
<div class="n" style="font-size:96px;line-height:.95">{valor}</div><div style="font-family:LS;font-weight:600;font-size:34px;margin-top:12px;line-height:1.1">{rotulo}</div></div>"""
pieces["P17_3"] = ct(f"""{marca_agua(700, -240, -220)}<div class="pad">{ISO}
<h2 style="font-size:60px;margin-top:70px">Con la experiencia de</h2>
<div style="display:flex;gap:22px;margin-top:44px">{dato("+27", "años formando visitadores médicos")}{dato("+30", "fuerzas de ventas administradas")}</div>
<div style="display:flex;gap:22px;margin-top:22px">{dato("+3.000", "egresados")}{dato("158", "promociones")}</div>
<div class="bar" style="margin-top:56px"></div>
<p style="margin-top:40px;font-size:40px">Cuéntanos qué necesita tu equipo para 2027.</p>
<div style="margin-top:auto;display:flex;gap:18px;align-items:center">{icono("chat", 64)}<span class="chip">WhatsApp 301 727 6517 · contraining.co</span></div>
</div>""", page="3/3")

# ---------- @contrainingfarma historias (H58 y H60 llevan voz: ver gen_historias_voz_s10.py) ----------
def kick(nombre, texto):
    return f'<div style="display:flex;gap:20px;align-items:center">{sello(nombre, 84)}<div class="kicker">{texto}</div></div>'
def deco():
    return marca_agua(900, -320, -260, .08) + franja(20) + franja(20, abajo=True)
def caja(nombre, texto):
    return f"""<div style="flex:1;background:#FFF8EA;border-radius:26px;padding:26px;display:flex;gap:18px;align-items:center">{icono(nombre, 64)}<span style="font-size:32px;line-height:1.2">{texto}</span></div>"""

pieces["H57"] = st(f"""{deco()}<div style="margin-top:auto">
{kick("calendario", "Diplomado en Visita Médica")}
<div style="font-family:LS;font-weight:600;font-size:60px;margin-top:40px">Faltan</div>
<div class="n" style="font-size:180px;line-height:.9;white-space:nowrap">11 semanas</div>
<h2 style="font-size:58px;margin-top:20px">para el inicio: 18 de febrero de 2027.</h2>
<div style="display:flex;gap:20px;margin-top:50px">{caja("reloj", "120 horas en 3 meses")}{caja("pantalla", "Virtual en vivo, 7:00 a 9:00 p. m.")}</div>
{CHIP}</div>{END}""")
pieces["H59"] = st(f"""{deco()}<div style="margin-top:auto">
{kick("etiqueta", "Diplomado en Visita Médica")}
<h1 style="font-size:116px;margin-top:40px">¿Conoces a un egresado?</h1>
<div class="bar" style="margin-top:50px"></div>
<div class="n" style="font-size:220px;line-height:.9;margin-top:40px">12 %</div>
<h2 style="font-size:58px;margin-top:20px">de descuento para referidos de egresados y por pronto pago.</h2>
{CHIP}</div>{END}""")
pieces["H61"] = st(f"""{deco()}<div style="margin-top:auto">
{kick("calendario", "Para laboratorios")}
<h1 style="font-size:104px;margin-top:40px">¿Quién coordina la formación de tu equipo en 2027?</h1>
<div class="bar" style="margin-top:50px"></div>
<h2 style="font-size:58px;margin-top:40px">Coordinamos programas de formación para fuerzas de ventas.</h2>
{CHIP}</div>{END}""")
pieces["H62"] = st(f"""{deco()}<div style="margin-top:auto">
{kick("equipo", "Para laboratorios")}
<h1 style="font-size:100px;margin-top:40px">¿Tu fuerza de ventas llega completa al primer ciclo de 2027?</h1>
<div style="display:flex;gap:18px;margin-top:50px">{caja("lupa", "Reclutamiento")}{caja("diana", "Entrenamiento a la medida")}</div>
<p style="margin-top:40px;font-size:42px">Más de 30 fuerzas de ventas administradas.</p>
{CHIP}</div>{END}""")
pieces["H63"] = st(f"""{deco()}<div style="margin-top:auto">
{kick("docente", "Diplomado en Visita Médica")}
<h1 style="font-size:108px;margin-top:40px">Tres partes, una formación</h1>
<div style="margin-top:40px">
{tarjeta("docente", "Teoría farmacéutica", "para hablar con el médico con criterio.")}
{tarjeta("diana", "Entrenamiento comercial", "con docentes con experiencia en la industria.")}
{tarjeta("maletin", "Acompañamiento", "para la inserción laboral.")}
</div>
{CHIP}</div>{END}""")

if __name__ == "__main__":
    only = sys.argv[1:] or list(pieces)
    OUT = os.environ["OUT"]; os.makedirs(OUT, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch()
        for k in only:
            w, h = (1080, 1920) if k.startswith("H") else (1080, 1350)
            pg = b.new_page(viewport={"width": w, "height": h})
            path = f"{OUT}/_{k}.html"; open(path, "w").write(pieces[k])
            pg.goto(f"file://{path}"); pg.wait_for_timeout(400)
            pg.screenshot(path=f"{OUT}/{k}.png"); pg.close()
        b.close()
    print("ok", len(only))
