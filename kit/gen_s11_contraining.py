"""Semana 11 (10 al 16 de diciembre de 2026): LinkedIn de Joaquín y @contrainingfarma.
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

# L27 · Neutro (confianza) · jueves 10 de diciembre, 11:00
pieces["L27"] = info("¿Usted confía<br>en su jefe?", "Líderes que confían en su jefe directo, según DDI",
    """<div style="display:flex;gap:40px;margin-top:40px;align-items:flex-end">"""
    + columna(46, "2022", "var(--piedra)", 3.6, 300) + columna(29, "2024", "var(--carbon)", 3.6, 300) + "</div>"
    + """<p style="margin-top:24px;font-size:32px;line-height:1.35;font-weight:600">17 puntos menos en dos años.</p>
<p style="margin-top:14px;font-size:30px;line-height:1.4">El 71 % de los líderes reporta un aumento significativo de su estrés.</p>
<p style="margin-top:24px;font-family:FR;font-size:44px;font-weight:600;line-height:1.15">La confianza no se anuncia. Se construye en cada conversación.</p>""",
    "Fuente: DDI, Global Leadership Forecast 2025 (10.796 líderes y 2.185 profesionales de RR. HH., más de 50 países). Datos mundiales, no de Colombia.",
    "Joaquín Piña · Coach ontológico ICF", "var(--carbon)", tsize=92)

# L28 · Contraining (laboratorios) · martes 15 de diciembre, 11:00
pieces["L28"] = info("¿Dónde crece<br>el mercado?", "Ventas de medicamentos en Colombia, enero a marzo de 2026",
    cuenta(5.04, "$5,04 billones", "Canal institucional · +9,4 %", "var(--piedra)", 5.04)
    + cuenta(3.01, "$3,01 billones", "Canal comercial · +24,3 %", "var(--sea)", 5.04)
    + """<p style="margin-top:34px;font-size:30px;line-height:1.4">Total: <b>$8,05 billones</b> (+14,5 %) y <b>310,8 millones</b> de unidades, 200,7 millones de ellas en el canal comercial. Crecimientos frente a enero-marzo de 2025.</p>
<p style="margin-top:22px;font-family:FR;font-size:44px;font-weight:600;line-height:1.15">Dos canales, dos ritmos, dos conversaciones.</p>""",
    "Fuente: Asinfar, Observatorio de Medicamentos Radar Farmacéutico, citado por Consultorsalud (31 de julio de 2026). Datos de Colombia.",
    "Joaquín Piña · Contraining", "var(--sea)", f"{A}/iso_ct.png", tsize=96)

# L29 · IP360 (la prima) · miércoles 16 de diciembre, 11:00
pieces["L29"] = info("¿Tiene un plan<br>para su prima?", "Lo que dicen los colombianos sobre su dinero extra",
    barra(55, "Asegura tener un plan para su prima", "var(--piedra)")
    + barra(88, "Ve sus ingresos extra diluirse en el día a día", "var(--carbon)")
    + barra(79, "Se ha arrepentido alguna vez del uso que les dio", "var(--carbon)")
    + """<p style="margin-top:34px;font-size:30px;line-height:1.4">Solo el <b>23,5 %</b> alcanza lo que el estudio llama una estabilidad financiera real.</p>
<p style="margin-top:22px;font-family:FR;font-size:44px;font-weight:600;line-height:1.15">Tener un plan no es cumplirlo.</p>""",
    "Fuente: MejorCDT, Índice de Arrepentimiento Financiero 2026 (1.075 personas de 30 a 70 años en cinco ciudades, encuestadas del 17 al 27 de noviembre de 2025). Datos de Colombia.",
    "Joaquín Piña · IP360", "#D4AF37", tsize=92)

# ---------- @contrainingfarma publicaciones ----------
from visual_ct import icono, sello, tarjeta, marca_agua, circulo, franja, calendario, precios
def hito(nombre, cuando, que, color="#FFF8EA"):
    return f"""<div style="display:flex;gap:30px;align-items:center;background:{color};border-radius:30px;padding:28px 32px;margin-top:22px">
{sello(nombre, 110)}<div><div style="font-family:LS;font-weight:700;font-size:40px;color:var(--sea);line-height:1.05">{cuando}</div>
<div style="font-size:31px;line-height:1.3;margin-top:6px">{que}</div></div></div>"""
def dato(valor, rotulo):
    return f"""<div style="flex:1;background:#FFF8EA;border-radius:28px;padding:34px 30px;border-top:12px solid var(--apr)">
<div class="n" style="font-size:96px;line-height:.95">{valor}</div><div style="font-family:LS;font-weight:600;font-size:34px;margin-top:12px;line-height:1.1">{rotulo}</div></div>"""

# P18 · Diplomado: clases en la noche · jueves 10 de diciembre, 18:00
pieces["P18_1"] = ct(f"""{marca_agua(820, -260, -240)}{franja(24)}<div class="pad">{LOGO_H}
<div style="margin-top:120px;display:flex;gap:22px;align-items:center">{sello("reloj", 96)}<div class="kicker">Diplomado en Visita Médica</div></div>
<h1 style="font-size:130px;margin-top:40px">¿Trabajas de día?</h1>
<div class="bar" style="margin-top:56px"></div>
<h2 style="font-size:60px;margin-top:40px">Las clases son en la noche: lunes a viernes, de 7:00 a 9:00 p. m.</h2>
{FOOT}</div>""", page="1/3")
pieces["P18_2"] = ct(f"""{franja(24)}<div class="pad">{ISO}
<h1 style="font-size:84px;margin-top:44px">Así funciona</h1>
<div style="margin-top:20px">
{hito("pantalla", "Virtual en vivo", "Clases en directo con docentes.")}
{hito("reloj", "7:00 a 9:00 p. m.", "De lunes a viernes.")}
{hito("calendario", "120 horas en 3 meses", "Inicio: 18 de febrero de 2027.")}
{hito("maletin", "Acompañamiento", "para la inserción laboral.")}
</div>{FOOT}</div>""", page="2/3")
pieces["P18_3"] = ct(f"""{marca_agua(700, -240, -220)}<div class="pad">{ISO}
<h2 style="font-size:56px;margin-top:60px">Qué incluye</h2>
{tarjeta("diana", "Teoría farmacéutica", "y entrenamiento comercial.")}
{tarjeta("docente", "Docentes", "con experiencia en la industria farmacéutica.")}
<div style="margin-top:40px;font-size:36px">Inversión</div>
<div class="n" style="font-size:120px;line-height:1;margin-top:6px">$3.110.000</div>
<div style="margin-top:30px;background:var(--peach);padding:26px 32px;border-radius:26px;display:flex;gap:24px;align-items:center">{icono("etiqueta", 64)}
<span style="font-size:34px;line-height:1.3"><b style="font-family:LS">12 % de descuento</b> para referidos de egresados y por pronto pago.</span></div>
<div style="margin-top:auto;display:flex;gap:18px;align-items:center">{icono("chat", 64)}<span class="chip">WhatsApp 301 727 6517 · contraining.co</span></div>
</div>""", page="3/3")

# P19 · Laboratorios: seguimiento · martes 15 de diciembre, 19:00 (hora ajustada)
pieces["P19_1"] = ct(f"""{marca_agua(820, -260, -240)}{franja(24)}<div class="pad">{LOGO_H}
<div style="margin-top:120px;display:flex;gap:22px;align-items:center">{sello("grafica", 96)}<div class="kicker">Para laboratorios</div></div>
<h1 style="font-size:104px;margin-top:40px">Tu equipo ya está entrenado. ¿Quién hace el seguimiento en campo?</h1>
<div class="bar" style="margin-top:50px"></div>
<h2 style="font-size:56px;margin-top:36px">El entrenamiento no termina en el aula.</h2>
{FOOT}</div>""", page="1/3")
pieces["P19_2"] = ct(f"""{franja(24)}<div class="pad">{ISO}
<h1 style="font-size:88px;margin-top:50px">Lo que hacemos por tu laboratorio</h1>
<div style="margin-top:30px">
{tarjeta("grafica", "Seguimiento", "de la fuerza de ventas.")}
{tarjeta("diana", "Entrenamiento a la medida", "de tu fuerza de ventas.")}
{tarjeta("equipo", "Outsourcing", "de fuerzas de ventas.")}
</div>{FOOT}</div>""", page="2/3")
pieces["P19_3"] = ct(f"""{marca_agua(700, -240, -220)}<div class="pad">{ISO}
<h2 style="font-size:60px;margin-top:70px">Con la experiencia de</h2>
<div style="display:flex;gap:22px;margin-top:44px">{dato("+30", "fuerzas de ventas administradas")}{dato("+27", "años formando visitadores médicos")}</div>
<div class="bar" style="margin-top:60px"></div>
<p style="margin-top:50px;font-family:LS;font-weight:600;font-size:64px;line-height:1.15">Cuéntanos cómo trabaja hoy tu equipo.</p>
<div style="margin-top:auto;display:flex;gap:18px;align-items:center">{icono("chat", 64)}<span class="chip">WhatsApp 301 727 6517 · contraining.co</span></div>
</div>""", page="3/3")

# ---------- @contrainingfarma historias (todas como imagen: voz suspendida desde el 30 de noviembre) ----------
def kick(nombre, texto):
    return f'<div style="display:flex;gap:20px;align-items:center">{sello(nombre, 84)}<div class="kicker">{texto}</div></div>'
def deco():
    return marca_agua(900, -320, -260, .08) + franja(20) + franja(20, abajo=True)
def caja(nombre, texto):
    return f"""<div style="flex:1;background:#FFF8EA;border-radius:26px;padding:26px;display:flex;gap:18px;align-items:center">{icono(nombre, 64)}<span style="font-size:32px;line-height:1.2">{texto}</span></div>"""

pieces["H64"] = st(f"""{deco()}<div style="margin-top:auto">
{kick("reloj", "Diplomado en Visita Médica")}
<h1 style="font-size:130px;margin-top:40px">¿Trabajas de día?</h1>
<h2 style="font-size:60px;margin-top:30px">Clases de lunes a viernes, de 7:00 a 9:00 p. m., virtuales en vivo.</h2>
<div style="display:flex;gap:18px;margin-top:44px">{caja("reloj", "120 horas en 3 meses")}{caja("calendario", "Inicio: 18 de febrero de 2027")}</div>
{CHIP}</div>{END}""")
pieces["H65"] = st(f"""{deco()}<div style="margin-top:auto">
{kick("grafica", "Para laboratorios")}
<h1 style="font-size:100px;margin-top:40px">¿Qué pasa en la visita cuando nadie la acompaña?</h1>
<div class="bar" style="margin-top:50px"></div>
<h2 style="font-size:58px;margin-top:40px">Hacemos seguimiento de la fuerza de ventas de tu laboratorio.</h2>
<p style="margin-top:30px;font-size:42px">Más de 30 fuerzas de ventas administradas.</p>
{CHIP}</div>{END}""")
pieces["H66"] = st(f"""{deco()}<div style="margin-top:auto">
{kick("docente", "Diplomado en Visita Médica")}
<div class="n" style="font-size:240px;line-height:.9;margin-top:40px">+3.000</div>
<h2 style="font-size:62px;margin-top:20px">egresados en más de 27 años formando visitadores médicos.</h2>
<div class="bar" style="margin-top:50px"></div>
<p style="margin-top:40px;font-size:44px">La próxima promoción inicia el 18 de febrero de 2027.</p>
{CHIP}</div>{END}""")
pieces["H67"] = st(f"""{deco()}<div style="margin-top:auto">
{kick("diana", "Para laboratorios")}
<h1 style="font-size:104px;margin-top:40px">Tu laboratorio no es igual a otro.</h1>
<h2 style="font-size:60px;margin-top:30px">Tu entrenamiento tampoco debería serlo.</h2>
<div style="display:flex;gap:18px;margin-top:50px">{caja("diana", "Entrenamiento a la medida de tu fuerza de ventas")}</div>
{CHIP}</div>{END}""")
pieces["H68"] = st(f"""{deco()}<div style="margin-top:auto">
{kick("calendario", "Diplomado en Visita Médica")}
<div style="font-family:LS;font-weight:600;font-size:60px;margin-top:40px">Faltan</div>
<div class="n" style="font-size:200px;line-height:.9;white-space:nowrap">66 días</div>
<h2 style="font-size:58px;margin-top:20px">para el inicio: 18 de febrero de 2027.</h2>
<div style="margin-top:50px;background:var(--peach);padding:28px 30px;border-radius:26px;display:flex;gap:22px;align-items:center">{icono("etiqueta", 64)}
<span style="font-size:34px;line-height:1.3">$3.110.000. <b style="font-family:LS">12 % de descuento</b> para referidos de egresados y por pronto pago.</span></div>
{CHIP}</div>{END}""")
pieces["H69"] = st(f"""{deco()}<div style="margin-top:auto">
{kick("equipo", "Para laboratorios")}
<h1 style="font-size:116px;margin-top:40px">Entrenar es el comienzo.</h1>
<h2 style="font-size:64px;margin-top:30px">¿Quién hace el seguimiento en campo?</h2>
<div style="display:flex;gap:18px;margin-top:50px">{caja("grafica", "Seguimiento de la fuerza de ventas")}{caja("equipo", "Outsourcing de fuerzas de ventas")}</div>
{CHIP}</div>{END}""")
pieces["H70"] = st(f"""{deco()}<div style="margin-top:auto">
{kick("maletin", "Diplomado en Visita Médica")}
<h1 style="font-size:120px;margin-top:40px">No solo clases</h1>
<h2 style="font-size:60px;margin-top:30px">El diplomado incluye acompañamiento para la inserción laboral.</h2>
<div style="display:flex;gap:18px;margin-top:50px">{caja("docente", "Teoría farmacéutica")}{caja("diana", "Entrenamiento comercial")}</div>
{CHIP}</div>{END}""")

# ---------- Prueba de dos semanas (aprobada por Joaquín el 7 de diciembre): carruseles guía de 7 láminas ----------
for k in [k for k in pieces if k.startswith(("P18_", "P19_"))]: del pieces[k]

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

# P18 · Diplomado (checklist) · jueves 10 de diciembre, 18:00
Q18 = ["¿Por qué quiero trabajar en la industria farmacéutica?",
       "¿Puedo explicar con mis palabras para qué sirve un medicamento y cómo actúa?",
       "¿Sé presentar un producto de forma clara y corta?",
       "¿Qué hago cuando un médico me dice que no tiene tiempo?",
       "¿Sé escuchar antes de hablar del producto?",
       "¿Cómo organizaría mi semana si tengo muchos médicos por visitar?",
       "¿Tengo a alguien que me acompañe a entrar a la industria?"]
pieces["P18_1"] = portada("Checklist · Visita médica", "lupa", "7 preguntas antes de buscar trabajo como visitador médico", "Respóndelas por escrito. Las que te cuesten te dicen qué preparar.", "1/7")
pieces["P18_2"] = lamina([(1, Q18[0]), (2, Q18[1])], "2/7")
pieces["P18_3"] = lamina([(3, Q18[2]), (4, Q18[3])], "3/7")
pieces["P18_4"] = lamina([(5, Q18[4]), (6, Q18[5])], "4/7")
pieces["P18_5"] = lamina_final(7, Q18[6], "5/7", 7)
pieces["P18_6"] = ct(f"""{franja(24)}<div class="pad">{ISO}
<h1 style="font-size:80px;margin-top:44px">Lo que trabaja el Diplomado en Visita Médica</h1>
<div style="margin-top:24px">
{tarjeta("docente", "Teoría farmacéutica", "Relacionada con la pregunta 02.")}
{tarjeta("diana", "Entrenamiento comercial", "Relacionado con las preguntas 03 a 06.")}
{tarjeta("maletin", "Acompañamiento para la inserción laboral", "Relacionado con la pregunta 07.")}
</div>{FOOT}</div>""", page="6/7")
pieces["P18_7"] = ct(f"""{marca_agua(700, -240, -220)}<div class="pad">{ISO}
<div style="margin-top:60px;display:flex;gap:22px;align-items:center">{sello("calendario", 96)}<div class="kicker">Diplomado en Visita Médica</div></div>
<h2 style="font-size:60px;margin-top:30px">Inicio: 18 de febrero de 2027</h2>
<p style="margin-top:20px;font-size:36px">120 horas en 3 meses · Virtual en vivo, lunes a viernes, 7:00 a 9:00 p. m. · $3.110.000 · 12 % de descuento para referidos de egresados y por pronto pago.</p>
<div class="bar" style="margin-top:44px"></div>
<p style="margin-top:36px;font-family:LS;font-weight:600;font-size:52px;line-height:1.15">Envíaselo a quien está pensando en entrar a la industria.</p>
<div style="margin-top:auto;display:flex;gap:18px;align-items:center">{icono("chat", 64)}<span class="chip">WhatsApp 301 727 6517 · contraining.co</span></div>
</div>""", page="7/7")

# P19 · Laboratorios (checklist para gerentes) · martes 15 de diciembre, 19:00 (hora ajustada)
Q19 = ["¿Sabes qué pasa en la visita, no solo cuántas se hicieron?",
       "¿Cada visitador sabe qué se espera de él en cada visita?",
       "¿Alguien acompaña visitas en campo con regularidad?",
       "¿Lo que se entrenó se ve en la conversación con el médico?",
       "¿Tus gerentes de distrito dan retroalimentación después de acompañar?",
       "¿Mides algo más que la cobertura?",
       "¿Sabes qué visitador necesita qué entrenamiento?"]
pieces["P19_1"] = portada("Para laboratorios · Checklist", "grafica", "7 preguntas para revisar el seguimiento de tu fuerza de ventas", "Respóndelas con tu equipo antes del próximo ciclo.", "1/7")
pieces["P19_2"] = lamina([(1, Q19[0]), (2, Q19[1])], "2/7")
pieces["P19_3"] = lamina([(3, Q19[2]), (4, Q19[3])], "3/7")
pieces["P19_4"] = lamina([(5, Q19[4]), (6, Q19[5])], "4/7")
pieces["P19_5"] = lamina_final(7, Q19[6], "5/7", 7)
pieces["P19_6"] = ct(f"""{franja(24)}<div class="pad">{ISO}
<h1 style="font-size:80px;margin-top:44px">¿Respondiste «no» a alguna? Trabajamos con laboratorios en:</h1>
<div style="margin-top:24px">
{tarjeta("grafica", "Seguimiento", "de la fuerza de ventas.")}
{tarjeta("diana", "Entrenamiento a la medida", "de tu fuerza de ventas.")}
{tarjeta("equipo", "Outsourcing", "de fuerzas de ventas.")}
</div>{FOOT}</div>""", page="6/7")
pieces["P19_7"] = ct(f"""{marca_agua(700, -240, -220)}<div class="pad">{ISO}
<h2 style="font-size:60px;margin-top:70px">Con la experiencia de</h2>
<div style="display:flex;gap:22px;margin-top:44px">{dato("+30", "fuerzas de ventas administradas")}{dato("+27", "años formando visitadores médicos")}</div>
<div class="bar" style="margin-top:56px"></div>
<p style="margin-top:40px;font-family:LS;font-weight:600;font-size:54px;line-height:1.15">Envíaselo a tu gerente de distrito.</p>
<div style="margin-top:auto;display:flex;gap:18px;align-items:center">{icono("chat", 64)}<span class="chip">WhatsApp 301 727 6517 · contraining.co</span></div>
</div>""", page="7/7")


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
