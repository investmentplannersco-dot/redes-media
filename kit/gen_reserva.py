"""Guías de reserva (sin fecha). Salen de P20, P21 e I30 de la semana 12, con ortografía y redacción revisadas."""
import os, sys
from playwright.sync_api import sync_playwright
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen_s12_contraining as c, gen_s12_ip360 as i
R = {f"R1_{n}": c.pieces[f"P20_{n}"] for n in range(1, 8)}
R |= {f"R2_{n}": c.pieces[f"P21_{n}"] for n in range(1, 8)}
R |= {f"R3_{n}": i.P[f"I30_{n}"] for n in range(1, 8)}
for k, a, b in [("R2_1", "Respóndelas antes de cerrar el año.", "Respóndelas antes de armar el calendario."),
                ("R3_2", "Si no puedes responderlas, lo tienes. Pero no lo conoces.", "Si no puedes responderlas, lo tienes, pero no lo conoces.")]:
    assert a in R[k], k
    R[k] = R[k].replace(a, b)
R = {k: v.replace(".»", "»") for k, v in R.items()}
if __name__ == "__main__":
    OUT = os.environ["OUT"]; os.makedirs(OUT, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch()
        for k in R:
            pg = b.new_page(viewport={"width": 1080, "height": 1350})
            path = f"{OUT}/_{k}.html"; open(path, "w").write(R[k])
            pg.goto(f"file://{path}"); pg.wait_for_timeout(400); pg.screenshot(path=f"{OUT}/{k}.png"); pg.close()
        b.close()
    print("ok", len(R))
