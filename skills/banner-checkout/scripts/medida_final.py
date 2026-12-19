#!/usr/bin/env python3
"""Medida final del banner de checkout (pasos 8 y 9 de la metodología).

Reescala la imagen ENTERA a la medida final (1738 x 905 por defecto), sin recortar,
y calcula cuánto se deforma un círculo con ese reescalado:

    círculo = (ancho_final / alto_final) / (ancho_origen / alto_origen)

Si el generador dibujó los círculos redondos, después del reescalado miden
ancho/alto = ese valor. Tiene que quedar entre 0,95 y 1,05; si no, la imagen se
descarta y se genera otra (la geometría no se arregla a mano).

Uso:
    python3 medida_final.py variante.png banner_checkout_<país>.png
    python3 medida_final.py variante.png salida.png --ancho 1738 --alto 905
    python3 medida_final.py variante.png --solo-medir

Código de salida: 0 si pasa la prueba del círculo, 2 si no pasa (no escribe salida).
"""
import argparse
import sys

from PIL import Image

MIN_CIRCULO, MAX_CIRCULO = 0.95, 1.05


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("entrada")
    ap.add_argument("salida", nargs="?")
    ap.add_argument("--ancho", type=int, default=1738)
    ap.add_argument("--alto", type=int, default=905)
    ap.add_argument("--solo-medir", action="store_true", help="solo informar, no escribir nada")
    a = ap.parse_args()

    img = Image.open(a.entrada)
    w, h = img.size
    circulo = (a.ancho / a.alto) / (w / h)
    ok = MIN_CIRCULO <= circulo <= MAX_CIRCULO

    print(f"origen: {w} x {h} (proporción {w / h:.3f})")
    print(f"destino: {a.ancho} x {a.alto} (proporción {a.ancho / a.alto:.3f})")
    print(f"círculo tras reescalar: {circulo:.3f} -> {'OK' if ok else 'NO PASA (generar de nuevo)'}")

    if (w, h) == (a.ancho, a.alto):
        print("ya está en la medida final: no hace falta reescalar.")

    if a.solo_medir or not a.salida:
        return 0 if ok else 2
    if not ok:
        print("no se escribe la salida: la deformación supera el 5 %.", file=sys.stderr)
        return 2

    out = img if (w, h) == (a.ancho, a.alto) else img.resize((a.ancho, a.alto), Image.LANCZOS)
    out.save(a.salida, "PNG")
    print(f"guardado: {a.salida}")
    print("recordatorio: medí igual un círculo real del banner (un check, un sello).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
