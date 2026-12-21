"""Semana 13 (21 al 30 de diciembre de 2026): LinkedIn de Joaquín y @contrainingfarma.
Reutiliza las plantillas y las piezas no publicadas de la semana 12 (gen_s12_contraining); aquí solo está lo nuevo."""
import os, sys
from playwright.sync_api import sync_playwright
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_contraining_personal import ct, st, FOOT, ISO, A
from visual_ct import icono, tarjeta, franja
import gen_s12_contraining as s12
from gen_s12_contraining import info, barra, cuenta, numv, portada2, lamina, lamina_final, final, kick, deco, caja, CHIP, END

# De la semana 12, sin publicar. No se usan L30 (repite L16), P20 y P21 (reserva) ni H74 (la cuenta regresiva ya pasó).
REUSO = ["L31", "L32", "H71", "H72", "H73", "H75", "H76", "H77"] + [f"P22_{i}" for i in range(1, 8)] + [f"P23_{i}" for i in range(1, 8)]
pieces = {k: s12.pieces[k] for k in REUSO}

# L33 · Neutro (reconocimiento) · jueves 24 de diciembre, 11:00
pieces["L33"] = info("¿A quién le debe<br>un gracias?", "Reconocimiento en el trabajo, según Gallup y Workhuman",
    numv("22 %", "de los empleados dice recibir la cantidad adecuada de reconocimiento por su trabajo. Igual que en 2022.", "var(--carbon)", 140)
    + numv("45 % menos", "de probabilidad de haber dejado su empresa dos años después, entre quienes reciben buen reconocimiento.", "var(--piedra)", 100)
    + """<p style="margin-top:34px;font-family:FR;font-size:42px;font-weight:600;line-height:1.15">Un gracias preciso dice qué hizo la persona y qué cambió por eso.</p>""",
    "Fuente: Gallup y Workhuman, seguimiento a cerca de 3.500 empleados de 2022 a 2024 (18 de septiembre de 2024). Datos de Estados Unidos, no de Colombia.",
    "Joaquín Piña · Coach ontológico ICF", "var(--carbon)", tsize=92)

# L34 · Contraining (mercado) · martes 29 de diciembre, 11:00
pieces["L34"] = info("Más unidades<br>no es más valor.", "Producción nacional de medicamentos, Colombia, 2025",
    cuenta(792, "792 de 1.337 millones", "Unidades", "var(--sea)", 1337)
    + cuenta(8.9, "$8,9 de $32,47 billones", "Ventas", "var(--piedra)", 32.47)
    + """<p style="margin-top:32px;font-size:30px;line-height:1.4">Las plantas nacionales ponen cerca del <b>60&nbsp;%</b> de las unidades y el <b>27,4&nbsp;%</b> del valor.</p>
<p style="margin-top:12px;font-size:30px;line-height:1.4">Son <b>97 plantas certificadas</b> y más de <b>60.800 empleos</b> formales.</p>
<p style="margin-top:24px;font-family:FR;font-size:40px;font-weight:600;line-height:1.15">Cada portafolio pide una conversación distinta.</p>""",
    "Fuente: Asinfar, citada por Portafolio (6 de agosto de 2026). El 27,4 % es 8,9 ÷ 32,47. Datos de Colombia.",
    "Joaquín Piña · Contraining", "var(--sea)", f"{A}/iso_ct.png", tsize=92)

# L35 · IP360 (pensión) · miércoles 30 de diciembre, 11:00
pieces["L35"] = info("¿Cuántos mayores<br>tienen pensión?", "Colombianos de 65 años o más, según la Cepal",
    numv("44 %", "tiene algún tipo de protección pensional, contando los subsidios del Estado.", "var(--carbon)", 140)
    + numv("1 de cada 3", "hombres recibe una pensión por lo que cotizó. Entre las mujeres, la proporción es menor.", "#B08F22", 96)
    + """<p style="margin-top:28px;font-size:30px;line-height:1.4">En México, Bolivia, Paraguay, Uruguay, Chile y Argentina, más del <b>90&nbsp;%</b> recibe algún tipo de pensión.</p>
<p style="margin-top:20px;font-family:FR;font-size:42px;font-weight:600;line-height:1.15">La pensión no se improvisa.</p>""",
    "Fuente: Cepal, Panorama Social de América Latina y el Caribe 2026, citado por El Tiempo (17 dic. 2026) y El Colombiano (18 dic. 2026).",
    "Joaquín Piña · IP360", "#D4AF37", tsize=84)

# P24 · Visitadores activos: planear el territorio · martes 29 de diciembre, 18:00
Q = ["¿A qué médicos vas a ver primero en enero, y por qué a ellos?",
     "¿Qué quedó pendiente con cada uno en 2026?",
     "¿Qué le prometiste a un médico y todavía no cumples?",
     "¿Qué zona de tu territorio visitas menos de lo que deberías?",
     "¿Qué información nueva llevas a la primera visita del año?",
     "¿Qué vas a preguntar antes de presentar?",
     "¿Qué habilidad vas a entrenar en 2027?"]
pieces["P24_1"] = portada2("Para visitadores médicos · Guía", "diana", "¿Gerencias tu territorio o solo lo recorres?", "7 preguntas para planear tu primer ciclo de 2027.", "a tu colega de territorio.", "1/7")
pieces["P24_2"] = lamina([(1, Q[0]), (2, Q[1])], "2/7")
pieces["P24_3"] = lamina([(3, Q[2]), (4, Q[3])], "3/7")
pieces["P24_4"] = lamina([(5, Q[4]), (6, Q[5])], "4/7")
pieces["P24_5"] = lamina_final(7, Q[6], "5/7", 7)
pieces["P24_6"] = ct(f"""{franja(24)}<div class="pad">{ISO}
<h1 style="font-size:84px;margin-top:44px">Empieza por una sola.</h1>
<p style="margin-top:22px;font-size:40px;line-height:1.35">Elige la pregunta que dejaste en blanco y ponle fecha.</p>
<div style="margin-top:24px">
{tarjeta("lupa", "¿Qué voy a hacer?", "________________________")}
{tarjeta("equipo", "¿Con qué médico?", "________________________")}
{tarjeta("calendario", "¿Qué día de enero?", "________________________")}
</div><div class="foot"><span>Guárdalo y llénalo antes de tu primera visita</span></div></div>""", page="6/7")
pieces["P24_7"] = final("El territorio también se planea.", "Más de 27 años formando visitadores médicos en Colombia.", "Guárdalo para tu primer día de ruta.", "Envíaselo a tu colega de territorio.", "7/7")

# Historias nuevas (12:00)
pieces["H78"] = st(f"""{deco()}<div style="margin-top:auto">
{kick("equipo", "Contraining")}
<h1 style="font-size:150px;margin-top:40px">Feliz Navidad</h1>
<div class="bar" style="margin-top:50px"></div>
<h2 style="font-size:62px;margin-top:40px">a quienes hacen de la visita médica una profesión, y a las familias que los esperan en casa.</h2>
</div>{END}""")
pieces["H79"] = st(f"""{deco()}<div style="margin-top:auto">
{kick("calendario", "Diplomado en Visita Médica")}
<div style="font-family:LS;font-weight:600;font-size:60px;margin-top:40px">Faltan</div>
<div class="n" style="font-size:200px;line-height:.9;white-space:nowrap">53 días</div>
<h2 style="font-size:58px;margin-top:20px">para el inicio: 18 de febrero de 2027.</h2>
<div style="margin-top:50px;background:var(--peach);padding:28px 30px;border-radius:26px;display:flex;gap:22px;align-items:center">{icono("etiqueta", 64)}
<span style="font-size:34px;line-height:1.3">$3.110.000. <b style="font-family:LS">12 % de descuento</b> para referidos de egresados y por pronto pago.</span></div>
{CHIP}</div>{END}""")
pieces["H80"] = st(f"""{deco()}<div style="margin-top:auto">
{kick("diana", "Para visitadores médicos")}
<h1 style="font-size:116px;margin-top:40px">¿Gerencias tu territorio o solo lo recorres?</h1>
<div class="bar" style="margin-top:50px"></div>
<h2 style="font-size:58px;margin-top:40px">Hoy a las 6:00 p. m. publicamos 7 preguntas para planear tu primer ciclo de 2027.</h2>
</div>{END}""")

# Corrección de ortografía y redacción (21 de diciembre): el punto no va dentro de las comillas de cierre.
CORR = [
    ("L31", "¿Qué le gana<br>el tiempo al médico?", "¿Cómo se gana<br>el tiempo del médico?"),
    ("L31", "o demasiado vendedor", "o demasiado insistente en vender"),
    ("L32", "En los fondos privados se retiraron", "En 2025, de los fondos privados se retiraron"),
    ("L33", "¿A quién le debe<br>un gracias?", "¿A quién le debe<br>las gracias?"),
    ("L33", "Un gracias preciso dice qué hizo la persona y qué cambió por eso.", "Un agradecimiento preciso dice qué hizo la persona y qué cambió gracias a eso."),
    ("L34", "Más unidades<br>no es más valor.", "Más unidades no<br>significan más valor."),
    ("L34", "nacionales ponen", "nacionales aportan"),
    ("L35", "¿Cuántos mayores<br>tienen pensión?", "¿Cuántos adultos<br>mayores tienen pensión?"),
    ("L35", "contando los subsidios", "incluidos los subsidios"),
    ("H72", "virtuales en vivo", "virtuales y en vivo"),
    ("H78", "una profesión, y a", "una profesión y a"),
    ("P22_5", "lo que no sé?", "lo que no sabía?"),
    ("P24_2", "en enero, y por qué", "en enero y por qué"),
]
def corregir(d, corr):
    for k, a, b in corr:
        assert a in d[k], (k, a)
        d[k] = d[k].replace(a, b)
    for k in d:
        d[k] = d[k].replace(".»", "»")
corregir(pieces, CORR)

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
