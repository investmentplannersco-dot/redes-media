"""Semana 12 (17 al 23 de diciembre de 2026): LinkedIn de Joaquín y @contrainingfarma.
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

def columna(pct, anio, color, k=4.4, alto=400):
    return f"""<div style="flex:1;display:flex;flex-direction:column;justify-content:flex-end;align-items:center;height:{alto}px">
<div style="font-family:FR;font-size:84px;font-weight:600">{pct} %</div>
<div style="width:230px;height:{pct*k:.0f}px;flex:none;background:{color};margin-top:12px"></div>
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

# ---------- @contrainingfarma publicaciones ----------
from visual_ct import icono, sello, tarjeta, marca_agua, circulo, franja, calendario, precios
def hito(nombre, cuando, que, color="#FFF8EA"):
    return f"""<div style="display:flex;gap:30px;align-items:center;background:{color};border-radius:30px;padding:28px 32px;margin-top:22px">
{sello(nombre, 110)}<div><div style="font-family:LS;font-weight:700;font-size:40px;color:var(--sea);line-height:1.05">{cuando}</div>
<div style="font-size:31px;line-height:1.3;margin-top:6px">{que}</div></div></div>"""
def dato(valor, rotulo):
    return f"""<div style="flex:1;background:#FFF8EA;border-radius:28px;padding:34px 30px;border-top:12px solid var(--apr)">
<div class="n" style="font-size:96px;line-height:.95">{valor}</div><div style="font-family:LS;font-weight:600;font-size:34px;margin-top:12px;line-height:1.1">{rotulo}</div></div>"""

# ---------- @contrainingfarma historias (todas como imagen: voz suspendida desde el 30 de noviembre) ----------
def kick(nombre, texto):
    return f'<div style="display:flex;gap:20px;align-items:center">{sello(nombre, 84)}<div class="kicker">{texto}</div></div>'
def deco():
    return marca_agua(900, -320, -260, .08) + franja(20) + franja(20, abajo=True)
def caja(nombre, texto):
    return f"""<div style="flex:1;background:#FFF8EA;border-radius:26px;padding:26px;display:flex;gap:18px;align-items:center">{icono(nombre, 64)}<span style="font-size:32px;line-height:1.2">{texto}</span></div>"""

def pregunta(n, texto):
    return f"""<div style="background:#FFF8EA;border-radius:30px;padding:40px 40px;margin-top:30px">
<div style="display:flex;gap:26px;align-items:flex-start"><div class="n" style="font-size:64px;line-height:.9;min-width:90px">{n:02d}</div>
<div style="font-family:LS;font-weight:600;font-size:48px;line-height:1.12">{texto}</div></div>
<div style="margin:56px 0 0 116px;border-bottom:3px dashed var(--ash)"></div>
<div style="margin:56px 0 0 116px;border-bottom:3px dashed var(--ash)"></div>
<div style="margin:56px 0 16px 116px;border-bottom:3px dashed var(--ash)"></div></div>"""
def lamina(qs, pg, titulo=""):
    t = f'<div class="kicker" style="margin-top:40px">{titulo}</div>' if titulo else ""
    return ct(f"""{franja(24)}<div class="pad">{ISO}{t}<div style="margin-top:20px">{"".join(pregunta(n, q) for n, q in qs)}</div>
<div class="foot"><span>Guárdalo y respóndelo con calma</span></div></div>""", page=pg)
def lamina_final(n, q, pg, total):
    caja = f"""<div style="margin-top:40px;background:var(--peach);border-radius:30px;padding:40px">
<div class="kicker" style="color:var(--sea)">Tu resultado</div>
<div style="font-family:LS;font-weight:700;font-size:72px;margin-top:16px">____ de {total}</div>
<div style="font-size:34px;margin-top:10px">preguntas que respondiste sin dudar.</div></div>"""
    return ct(f"""{franja(24)}<div class="pad">{ISO}<div style="margin-top:20px">{pregunta(n, q)}</div>{caja}
<div class="foot"><span>Guárdalo y respóndelo con calma</span></div></div>""", page=pg)
def portada(kicker, icono_n, titulo, sub, pg):
    return ct(f"""{marca_agua(820, -260, -240)}{franja(24)}<div class="pad">{LOGO_H}
<div style="margin-top:110px;display:flex;gap:22px;align-items:center">{sello(icono_n, 96)}<div class="kicker">{kicker}</div></div>
<h1 style="font-size:104px;margin-top:40px">{titulo}</h1>
<div class="bar" style="margin-top:50px"></div>
<h2 style="font-size:52px;margin-top:36px">{sub}</h2>
<div class="foot"><span>Guárdalo · Desliza →</span></div></div>""", page=pg)


# ---------- Semana 12 ----------
# Propuesta aplicada (P1): el llamado a enviar sube a la portada de cada guía, además del cierre.
def portada2(kicker, icono_n, titulo, sub, envia, pg):
    return ct(f"""{marca_agua(820, -260, -240)}{franja(24)}<div class="pad">{LOGO_H}
<div style="margin-top:90px;display:flex;gap:22px;align-items:center">{sello(icono_n, 96)}<div class="kicker">{kicker}</div></div>
<h1 style="font-size:98px;margin-top:36px">{titulo}</h1>
<div class="bar" style="margin-top:44px"></div>
<h2 style="font-size:48px;margin-top:32px">{sub}</h2>
<div style="margin-top:36px;background:var(--peach);border-radius:24px;padding:22px 28px;display:flex;gap:20px;align-items:center">{icono("chat", 56)}<span style="font-size:32px;line-height:1.25"><b style="font-family:LS">Envíaselo</b> {envia}</span></div>
<div class="foot"><span>Guárdalo · Desliza →</span></div></div>""", page=pg)
def respuesta(n, q, a):
    return f"""<div style="flex:1;background:#FFF8EA;border-radius:30px;padding:44px 44px;display:flex;flex-direction:column;justify-content:center">
<div class="n" style="font-size:72px;line-height:.9">{n:02d}</div>
<div style="font-family:LS;font-weight:600;font-size:62px;line-height:1.1;margin-top:22px">{q}</div>
<div style="font-size:44px;line-height:1.3;margin-top:20px">{a}</div></div>"""
def lamina_r(items, pg, extra=""):
    return ct(f"""{franja(24)}<div class="pad">{ISO}<div style="margin-top:30px;flex:1;display:flex;flex-direction:column;gap:30px;padding-bottom:30px">{"".join(respuesta(n, q, a) for n, q, a in items)}{extra}</div>
<div class="foot"><span>Guárdalo para cuando lo vayas a decidir</span></div></div>""", page=pg)
def marca_lista(items):
    filas = "".join(f'<div style="display:flex;gap:22px;align-items:center;margin-top:22px"><div style="width:46px;height:46px;flex:none;border:4px solid var(--sea);border-radius:8px;background:#fff"></div><span style="font-size:40px">{t}</span></div>' for t in items)
    return f"""<div style="flex:1;background:var(--peach);border-radius:30px;padding:40px 44px"><div class="kicker" style="color:var(--sea)">Marca lo que ya tienes claro</div>{filas}</div>"""

def numv(n, etiqueta, color, size=110):
    return f"""<div style="margin-top:30px"><div style="font-family:FR;font-size:{size}px;font-weight:600;line-height:1;color:{color};white-space:nowrap">{n}</div>
<div style="font-size:31px;font-weight:600;line-height:1.3;margin-top:6px">{etiqueta}</div></div>"""

# L30 · Neutro (gerentes) · jueves 17 de diciembre, 11:00
pieces["L30"] = info("¿Quién motiva<br>al que motiva?", "Compromiso de los gerentes en el mundo, según Gallup",
    """<div style="display:flex;gap:40px;margin-top:40px;align-items:flex-end">"""
    + columna(27, "2024", "var(--piedra)", 6, 330) + columna(22, "2025", "var(--carbon)", 6, 330) + "</div>"
    + """<p style="margin-top:24px;font-size:32px;line-height:1.35;font-weight:600">5 puntos menos en un año; 9 menos desde 2022.</p>
<p style="margin-top:14px;font-size:30px;line-height:1.4">El compromiso de todos los empleados bajó al 20 % en 2025, desde el 23 % de 2022.</p>
<p style="margin-top:24px;font-family:FR;font-size:44px;font-weight:600;line-height:1.15">Antes de pedir compromiso, vale la pena revisar el propio.</p>""",
    "Fuente: Gallup, State of the Global Workplace 2026 (comunicado del 8 de abril de 2026). Datos mundiales, no de Colombia.",
    "Joaquín Piña · Coach ontológico ICF", "var(--carbon)", tsize=92)

# L31 · Contraining (laboratorios) · martes 22 de diciembre, 11:00
pieces["L31"] = info("¿Qué le gana<br>el tiempo al médico?", "Lo que dijeron 105 médicos de Estados Unidos en 2026",
    barra(94, "Información clínica nueva o relevante", "var(--sea)")
    + barra(72, "Preparación y conocimiento del visitador", "var(--sea)")
    + barra(57, "Uso eficiente y respetuoso de su tiempo", "var(--piedra)")
    + """<p style="margin-top:34px;font-size:30px;line-height:1.4">Lo que más les quita confianza: un visitador sin preparación (<b>26&nbsp;%</b>) o demasiado vendedor (<b>22&nbsp;%</b>).</p>
<p style="margin-top:22px;font-family:FR;font-size:44px;font-weight:600;line-height:1.15">La visita se gana antes de entrar.</p>""",
    "Fuente: ZoomRx, estudio «What Earns HCP Time» (105 médicos de EE. UU., 2026; publicado el 12 de agosto de 2026). Datos de Estados Unidos, no de Colombia.",
    "Joaquín Piña · Contraining", "var(--sea)", f"{A}/iso_ct.png", tsize=88)

# L32 · IP360 (cesantías) · miércoles 23 de diciembre, 11:00
pieces["L32"] = info("¿Sabe para qué<br>son sus cesantías?", "Cesantías en Colombia, según la Superintendencia Financiera",
    numv("13,3 millones", "de trabajadores afiliados a cesantías (diciembre de 2025).", "var(--carbon)")
    + numv("$18,17 billones", "consignados por los empleadores del 1 de enero al 16 de febrero de 2026 (+12,82&nbsp;% nominal).", "#B08F22")
    + """<p style="margin-top:34px;font-size:30px;line-height:1.4">En los fondos privados se retiraron <b>$11,65 billones</b>. La primera causa: la terminación del contrato (<b>35,6&nbsp;%</b>).</p>
<p style="margin-top:22px;font-family:FR;font-size:44px;font-weight:600;line-height:1.15">Ahorrar no es planear.</p>""",
    "Fuente: Superintendencia Financiera de Colombia, comunicado del 17 de febrero de 2026. Datos de Colombia.",
    "Joaquín Piña · IP360", "#D4AF37", tsize=88)

# P20 · Diplomado (guía de respuestas) · jueves 17 de diciembre, 18:00
pieces["P20_1"] = portada2("Guía · Diplomado en Visita Médica", "lupa", "7 respuestas antes de inscribirte", "Lo esencial del Diplomado en Visita Médica, en una sola guía.", "a quien está pensando en entrar a la industria.", "1/7")
pieces["P20_2"] = lamina_r([(1, "¿Cuándo empieza?", "El 18 de febrero de 2027."), (2, "¿Cuánto dura?", "120 horas en 3 meses.")], "2/7")
pieces["P20_3"] = lamina_r([(3, "¿Cómo son las clases?", "Virtuales y en vivo."), (4, "¿En qué horario?", "De lunes a viernes, de 7:00 a 9:00 p. m.")], "3/7")
pieces["P20_4"] = lamina_r([(5, "¿Quién enseña?", "Docentes con experiencia en la industria farmacéutica."), (6, "¿Qué se aprende?", "Teoría farmacéutica y entrenamiento comercial.")], "4/7")
pieces["P20_5"] = lamina_r([(7, "¿Y después del diplomado?", "Incluye acompañamiento para la inserción laboral.")], "5/7", marca_lista(["La fecha de inicio", "El horario", "La inversión", "Qué pasa después"]))
pieces["P20_6"] = ct(f"""{franja(24)}<div class="pad">{ISO}
<h1 style="font-size:84px;margin-top:44px">¿Y la inversión?</h1>
<div class="n" style="font-size:150px;line-height:1;margin-top:40px">$3.110.000</div>
<div style="margin-top:40px;background:var(--peach);padding:30px 34px;border-radius:26px;display:flex;gap:24px;align-items:center">{icono("etiqueta", 64)}
<span style="font-size:36px;line-height:1.3"><b style="font-family:LS">12 % de descuento</b> para referidos de egresados y por pronto pago.</span></div>
<div style="display:flex;gap:22px;margin-top:44px">{dato("+3.000", "egresados")}{dato("+27", "años formando visitadores médicos")}</div>
{FOOT}</div>""", page="6/7")
pieces["P20_7"] = ct(f"""{marca_agua(700, -240, -220)}<div class="pad">{ISO}
<h2 style="font-size:60px;margin-top:70px">¿Te quedó una pregunta?</h2>
<p style="margin-top:24px;font-size:40px;line-height:1.35">Escríbenos y te respondemos.</p>
<div class="bar" style="margin-top:50px"></div>
<p style="margin-top:44px;font-family:LS;font-weight:600;font-size:54px;line-height:1.15">1. Guárdalo para cuando lo vayas a decidir.<br>2. Envíaselo a quien está pensando en entrar a la industria.</p>
<div style="margin-top:auto;display:flex;gap:18px;align-items:center">{icono("chat", 64)}<span class="chip">WhatsApp 301 727 6517 · contraining.co</span></div>
</div>""", page="7/7")

# P21 · Laboratorios (checklist del plan de formación 2027) · martes 22 de diciembre, 18:00
Q21 = ["¿Qué productos o lanzamientos tiene tu equipo en el primer semestre de 2027?",
       "¿Qué necesita saber cada visitador sobre esos productos?",
       "¿Quién entra nuevo al equipo y cuándo empieza su formación?",
       "¿Qué habilidad comercial le cuesta más hoy a tu equipo?",
       "¿Quién coordina la formación y con qué calendario?",
       "¿Cómo vas a saber si lo entrenado se ve en la visita?",
       "¿Cuánto tiempo del ciclo le das al entrenamiento?"]
pieces["P21_1"] = portada2("Para laboratorios · Checklist", "calendario", "7 preguntas para el plan de formación 2027 de tu fuerza de ventas", "Respóndelas antes de cerrar el año.", "a quien arma el plan de formación en tu laboratorio.", "1/7")
pieces["P21_2"] = lamina([(1, Q21[0]), (2, Q21[1])], "2/7")
pieces["P21_3"] = lamina([(3, Q21[2]), (4, Q21[3])], "3/7")
pieces["P21_4"] = lamina([(5, Q21[4]), (6, Q21[5])], "4/7")
pieces["P21_5"] = lamina_final(7, Q21[6], "5/7", 7)
pieces["P21_6"] = ct(f"""{franja(24)}<div class="pad">{ISO}
<h1 style="font-size:80px;margin-top:44px">¿Alguna se quedó en blanco? Trabajamos con laboratorios en:</h1>
<div style="margin-top:24px">
{tarjeta("calendario", "Coordinación de programas de formación", "para tu fuerza de ventas.")}
{tarjeta("diana", "Entrenamiento a la medida", "de tu fuerza de ventas.")}
{tarjeta("equipo", "Reclutamiento", "de visitadores médicos.")}
</div>{FOOT}</div>""", page="6/7")
pieces["P21_7"] = ct(f"""{marca_agua(700, -240, -220)}<div class="pad">{ISO}
<h2 style="font-size:60px;margin-top:70px">Con la experiencia de</h2>
<div style="display:flex;gap:22px;margin-top:44px">{dato("+30", "fuerzas de ventas administradas")}{dato("158", "promociones")}</div>
<div class="bar" style="margin-top:56px"></div>
<p style="margin-top:40px;font-family:LS;font-weight:600;font-size:50px;line-height:1.15">1. Guárdalo para tu reunión de planeación.<br>2. Envíaselo a tu gerente de producto o de distrito.</p>
<div style="margin-top:auto;display:flex;gap:18px;align-items:center">{icono("chat", 64)}<span class="chip">WhatsApp 301 727 6517 · contraining.co</span></div>
</div>""", page="7/7")

# ---------- Ajuste por feedback del 15 de diciembre: P22 y P23 reemplazan a P20 y P21 (quedan en reserva) ----------
# Contenido base: carruseles compartidos por Joaquín (01-Entrevistas y 02-Laboratorios), pasados a la marca oficial y a 7 láminas.
def bloque(rotulo, texto, color="var(--peach)", size=42):
    return f"""<div style="background:{color};border-radius:30px;padding:40px 44px;margin-top:34px"><div class="kicker" style="color:var(--sea)">{rotulo}</div>
<div style="font-size:{size}px;line-height:1.32;margin-top:18px">{texto}</div></div>"""
def paso(n, tema, titulo, bloques, pie, pg):
    return ct(f"""{franja(24)}<div class="pad">{ISO}
<div style="display:flex;gap:26px;align-items:center;margin-top:44px"><div class="n" style="font-size:84px;line-height:.9">{n:02d}</div><div class="kicker">{tema}</div></div>
<h1 style="font-size:78px;margin-top:30px;line-height:1.06">{titulo}</h1>{bloques}
<div class="foot"><span>{pie}</span></div></div>""", page=pg)
def casillas(rotulo, items):
    filas = "".join(f'<div style="display:flex;gap:24px;align-items:center;margin-top:30px"><div style="width:50px;height:50px;flex:none;border:4px solid var(--sea);border-radius:8px;background:#fff"></div><span style="font-size:42px;line-height:1.22">{t}</span></div>' for t in items)
    return f"""<div style="background:#FFF8EA;border-radius:30px;padding:44px;margin-top:40px"><div class="kicker" style="color:var(--sea)">{rotulo}</div>{filas}</div>"""
def final(titulo, sub, uno, dos, pg):
    return ct(f"""{marca_agua(700, -240, -220)}<div class="pad">{ISO}
<h2 style="font-size:64px;margin-top:70px">{titulo}</h2><p style="margin-top:24px;font-size:40px;line-height:1.35">{sub}</p>
<div class="bar" style="margin-top:50px"></div>
<p style="margin-top:44px;font-family:LS;font-weight:600;font-size:54px;line-height:1.15">1. {uno}<br>2. {dos}</p>
<div style="margin-top:auto;display:flex;gap:18px;align-items:center">{icono("chat", 64)}<span class="chip">WhatsApp 301 727 6517 · contraining.co</span></div>
</div>""", page=pg)

# P22 · Diplomado: entrevista sin experiencia · jueves 17 de diciembre, 18:00
PE = "Guárdalo y practícalo en voz alta"
BL = "#FFF8EA"
pieces["P22_1"] = portada2("Carrera en la industria farmacéutica", "chat", "¿Sin experiencia en farma?", "3 preguntas de entrevista y cómo responderlas sin inventar experiencia.", "a quien se está preparando para una entrevista.", "1/7")
pieces["P22_2"] = paso(1, "Explicar", "«Cuéntame de una vez en la que explicaste algo complejo.»",
    bloque("Cómo responder", "Usa un ejemplo real de trabajo, estudio o práctica. Cuenta qué simplificaste y cómo supiste que te entendieron.")
    + bloque("Para empezar", "«Tenía que explicarle ____ a ____. Lo simplifiqué así: ____.»", BL), PE, "2/7")
pieces["P22_3"] = paso(2, "Abrir la visita", "«El médico solo tiene 30 segundos. ¿Qué haces?»",
    bloque("Cómo responder", "Pide permiso, abre con una pregunta relevante y comparte un solo punto. Si te pide volver después, respeta su tiempo.")
    + bloque("Para empezar", "«Doctor, ¿me permite una pregunta sobre ____?»", BL), PE, "3/7")
pieces["P22_4"] = paso(3, "Ganar confianza", "«¿Y si te preguntan algo que no sabes?»",
    bloque("Cómo responder", "Di que vas a verificarlo. Acuerda cuándo vuelves con la respuesta y cúmplelo.")
    + bloque("Para empezar", "«Prefiero verificarlo antes de responderle. ¿Le parece si vuelvo el ____?»", BL), PE, "4/7")
pieces["P22_5"] = ct(f"""{franja(24)}<div class="pad">{ISO}
<h1 style="font-size:84px;margin-top:44px">Ahora, en voz alta.</h1><p style="margin-top:22px;font-size:40px;line-height:1.35">Grábate respondiendo las tres. Después escúchate y marca:</p>
{casillas("Revisa tu respuesta", ["¿Usé un ejemplo que de verdad viví?", "¿Se entiende sin palabras técnicas?", "¿Respondí la pregunta que me hicieron?", "¿Dije con claridad lo que no sé?"])}
<div class="foot"><span>{PE}</span></div></div>""", page="5/7")
pieces["P22_6"] = ct(f"""{franja(24)}<div class="pad">{ISO}
<h1 style="font-size:88px;margin-top:44px">Esto se puede practicar.</h1>
<h2 style="font-size:48px;margin-top:26px">Diplomado en Visita Médica</h2>
<div style="margin-top:14px">
{tarjeta("calendario", "Inicia el 18 de febrero de 2027", "120 horas en 3 meses.")}
{tarjeta("reloj", "Virtual y en vivo", "Lunes a viernes, de 7:00 a 9:00 p. m.")}
{tarjeta("diana", "Entrenamiento comercial", "y acompañamiento para la inserción laboral.")}
</div>{FOOT}</div>""", page="6/7")
pieces["P22_7"] = final("¿Cuál de las tres te cuesta más?", "Cuéntanos en los comentarios.", "Guárdalo para antes de tu entrevista.", "Envíaselo a quien se está preparando.", "7/7")

# P23 · Laboratorios: ejercicio de entrenamiento · martes 22 de diciembre, 18:00
PL = "Guárdalo para tu próximo entrenamiento"
pieces["P23_1"] = portada2("Para laboratorios · Ejercicio", "diana", "¿Por qué todas las visitas suenan igual?", "Un ejercicio para equipos que ya dominan el producto.", "a quien entrena a tu fuerza de ventas.", "1/7")
pieces["P23_2"] = ct(f"""{franja(24)}<div class="pad">{ISO}
<h1 style="font-size:88px;margin-top:44px">Conocer el producto no basta.</h1>
<p style="margin-top:30px;font-size:44px;line-height:1.35">El equipo puede saberlo todo y decirle lo mismo a cada médico.</p>
<h2 style="font-size:50px;margin-top:50px">Qué necesitas para el ejercicio:</h2>
{casillas("Antes de empezar", ["Un producto que el equipo ya conozca", "Un visitador, alguien que haga de médico y un observador", "Dos intentos con el mismo caso"])}
<div class="foot"><span>{PL}</span></div></div>""", page="2/7")
pieces["P23_3"] = paso(1, "Diseña la práctica", "Un caso. Dos médicos. Dos preguntas distintas.",
    bloque("Médico A", "Quiere revisar la evidencia.", BL) + bloque("Médico B", "Pregunta por el acceso de sus pacientes.", BL)
    + bloque("La pregunta", "¿Cómo cambia la conversación?"), PL, "3/7")
pieces["P23_4"] = paso(2, "Cambia la apertura", "Una buena pregunta antes de presentar.",
    bloque("Primer intento", "El visitador hace la visita como siempre.", BL)
    + bloque("Segundo intento", "Cambia solo la apertura: escucha primero y elige qué información le sirve a ese médico."), PL, "4/7")
pieces["P23_5"] = ct(f"""{franja(24)}<div class="pad">{ISO}
<div style="display:flex;gap:26px;align-items:center;margin-top:44px"><div class="n" style="font-size:84px;line-height:.9">03</div><div class="kicker">Da retroalimentación</div></div>
<h1 style="font-size:78px;margin-top:30px;line-height:1.06">Evalúa tres cosas, no todo el discurso.</h1>
{casillas("Plantilla del observador", ["¿Escuchó antes de presentar?", "¿Eligió un solo mensaje pertinente?", "¿Dejó acordado un siguiente paso?"])}
{bloque("Una mejora para la próxima visita", "________________________")}
<div class="foot"><span>{PL}</span></div></div>""", page="5/7")
pieces["P23_6"] = ct(f"""{franja(24)}<div class="pad">{ISO}
<h1 style="font-size:84px;margin-top:44px">¿Lo hacemos con los casos de tu equipo?</h1>
<div style="margin-top:20px">
{tarjeta("diana", "Entrenamiento a la medida", "de tu fuerza de ventas.")}
{tarjeta("lupa", "Seguimiento", "de la fuerza de ventas.")}
</div>
<div style="display:flex;gap:22px;margin-top:40px">{dato("+30", "fuerzas de ventas administradas")}{dato("+27", "años formando visitadores médicos")}</div>
{FOOT}</div>""", page="6/7")
pieces["P23_7"] = final("Entrena una visita real.", "Si lo quieres aplicar con tu equipo, conversemos.", "Guárdalo para tu próximo entrenamiento.", "Envíaselo a tu gerente de distrito.", "7/7")

# Historias (12:00, todas como imagen)
pieces["H71"] = st(f"""{deco()}<div style="margin-top:auto">
{kick("calendario", "Para laboratorios")}
<h1 style="font-size:104px;margin-top:40px">¿Ya está el plan de formación de 2027?</h1>
<div class="bar" style="margin-top:50px"></div>
<h2 style="font-size:58px;margin-top:40px">Coordinamos programas de formación para tu fuerza de ventas.</h2>
<div style="display:flex;gap:18px;margin-top:44px">{caja("diana", "Entrenamiento a la medida")}</div>
{CHIP}</div>{END}""")
pieces["H72"] = st(f"""{deco()}<div style="margin-top:auto">
{kick("reloj", "Diplomado en Visita Médica")}
<div class="n" style="font-size:210px;line-height:.9;margin-top:40px">120 horas</div>
<h2 style="font-size:64px;margin-top:24px">en 3 meses, virtuales en vivo.</h2>
<div style="display:flex;gap:18px;margin-top:44px">{caja("reloj", "Lunes a viernes, 7:00 a 9:00 p. m.")}{caja("calendario", "Inicio: 18 de febrero de 2027")}</div>
{CHIP}</div>{END}""")
pieces["H73"] = st(f"""{deco()}<div style="margin-top:auto">
{kick("diana", "Para laboratorios")}
<h1 style="font-size:100px;margin-top:40px">¿Qué habilidad comercial le cuesta más a tu equipo?</h1>
<div class="bar" style="margin-top:50px"></div>
<h2 style="font-size:56px;margin-top:40px">Por ahí empieza un entrenamiento a la medida de tu fuerza de ventas.</h2>
{CHIP}</div>{END}""")
pieces["H74"] = st(f"""{deco()}<div style="margin-top:auto">
{kick("calendario", "Diplomado en Visita Médica")}
<div style="font-family:LS;font-weight:600;font-size:60px;margin-top:40px">Faltan</div>
<div class="n" style="font-size:200px;line-height:.9;white-space:nowrap">60 días</div>
<h2 style="font-size:58px;margin-top:20px">para el inicio: 18 de febrero de 2027.</h2>
<div style="margin-top:50px;background:var(--peach);padding:28px 30px;border-radius:26px;display:flex;gap:22px;align-items:center">{icono("etiqueta", 64)}
<span style="font-size:34px;line-height:1.3">$3.110.000. <b style="font-family:LS">12 % de descuento</b> para referidos de egresados y por pronto pago.</span></div>
{CHIP}</div>{END}""")
pieces["H75"] = st(f"""{deco()}<div style="margin-top:auto">
{kick("equipo", "Para laboratorios")}
<div class="n" style="font-size:240px;line-height:.9;margin-top:40px">+30</div>
<h2 style="font-size:62px;margin-top:20px">fuerzas de ventas administradas.</h2>
<div class="bar" style="margin-top:50px"></div>
<p style="margin-top:40px;font-size:46px;line-height:1.3">Outsourcing de fuerzas de ventas y seguimiento en campo para tu laboratorio.</p>
{CHIP}</div>{END}""")
pieces["H76"] = st(f"""{deco()}<div style="margin-top:auto">
{kick("docente", "Diplomado en Visita Médica")}
<h1 style="font-size:108px;margin-top:40px">Aprende con quienes conocen la industria.</h1>
<h2 style="font-size:58px;margin-top:30px">Docentes con experiencia en la industria farmacéutica.</h2>
<div style="display:flex;gap:18px;margin-top:50px">{caja("docente", "Teoría farmacéutica")}{caja("diana", "Entrenamiento comercial")}</div>
{CHIP}</div>{END}""")
pieces["H77"] = st(f"""{deco()}<div style="margin-top:auto">
{kick("lupa", "Para laboratorios")}
<h1 style="font-size:104px;margin-top:40px">¿Te faltan visitadores para el primer ciclo de 2027?</h1>
<div class="bar" style="margin-top:50px"></div>
<h2 style="font-size:58px;margin-top:40px">Reclutamos visitadores médicos y los entrenamos a la medida de tu laboratorio.</h2>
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
