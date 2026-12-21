#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
armar_pdf.py — junta las imagenes de una carpeta en un PDF, en orden.

    python armar_pdf.py --carpeta ./build --salida ebook.pdf

Usa Pillow si esta disponible. Si no esta, escribe el PDF con libreria estandar
embebiendo los JPEG tal cual (DCTDecode), asi que funciona sin pip install.

Controla tres cosas y avisa:
  · que no falte ninguna pagina de la secuencia (pXXX)
  · que todas midan lo mismo
  · que el PDF no pase de 50 MB (arriba de eso casi toda plataforma de venta
    obliga a entregar por link de descarga externa)
"""

import argparse
import io
import os
import re
import struct
import sys

LIMITE_MB = 50


def orden(nombre):
    m = re.match(r"^[a-zA-Z]?(\d+)", os.path.basename(nombre))
    return (int(m.group(1)) if m else 10 ** 9, os.path.basename(nombre))


def medidas_jpeg(ruta):
    """(ancho, alto) de un JPEG leyendo los marcadores SOF."""
    with io.open(ruta, "rb") as f:
        if f.read(2) != b"\xff\xd8":
            return None
        while True:
            b = f.read(1)
            if not b:
                return None
            if b != b"\xff":
                continue
            while b == b"\xff":
                b = f.read(1)
            marcador = b[0]
            if marcador in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7,
                            0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
                f.read(3)
                alto, ancho = struct.unpack(">HH", f.read(4))
                return ancho, alto
            largo = struct.unpack(">H", f.read(2))[0]
            f.seek(largo - 2, 1)


def pdf_desde_jpegs(rutas, salida):
    """Escritor de PDF minimo: una pagina por JPEG, sin dependencias."""
    objetos = []

    def add(cuerpo):
        objetos.append(cuerpo)
        return len(objetos)

    add(b"")  # 1 = catalogo (se completa al final)
    add(b"")  # 2 = arbol de paginas
    ids_pagina = []
    for r in rutas:
        m = medidas_jpeg(r)
        if not m:
            raise ValueError("no es un JPEG valido: %s" % r)
        w, h = m
        with io.open(r, "rb") as f:
            datos = f.read()
        img = add(b"<< /Type /XObject /Subtype /Image /Width %d /Height %d "
                  b"/ColorSpace /DeviceRGB /BitsPerComponent 8 /Filter /DCTDecode "
                  b"/Length %d >>\nstream\n" % (w, h, len(datos)) + datos + b"\nendstream")
        cont = (b"q\n%d 0 0 %d 0 0 cm\n/Im0 Do\nQ\n" % (w, h))
        con = add(b"<< /Length %d >>\nstream\n" % len(cont) + cont + b"\nendstream")
        pag = add(b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 %d %d] "
                  b"/Resources << /XObject << /Im0 %d 0 R >> >> /Contents %d 0 R >>"
                  % (w, h, img, con))
        ids_pagina.append(pag)

    objetos[0] = b"<< /Type /Catalog /Pages 2 0 R >>"
    kids = b" ".join(b"%d 0 R" % i for i in ids_pagina)
    objetos[1] = (b"<< /Type /Pages /Count %d /Kids [%s] >>" % (len(ids_pagina), kids))

    with io.open(salida, "wb") as f:
        f.write(b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n")
        offsets = []
        for i, cuerpo in enumerate(objetos, start=1):
            offsets.append(f.tell())
            f.write(b"%d 0 obj\n" % i + cuerpo + b"\nendobj\n")
        xref = f.tell()
        f.write(b"xref\n0 %d\n" % (len(objetos) + 1))
        f.write(b"0000000000 65535 f \n")
        for o in offsets:
            f.write(b"%010d 00000 n \n" % o)
        f.write(b"trailer\n<< /Size %d /Root 1 0 R >>\nstartxref\n%d\n%%%%EOF\n"
                % (len(objetos) + 1, xref))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--carpeta", default="./build")
    ap.add_argument("--salida", default="ebook.pdf")
    ap.add_argument("--calidad", type=int, default=88)
    a = ap.parse_args()

    exts = (".png", ".jpg", ".jpeg", ".webp")
    archivos = sorted((os.path.join(a.carpeta, x) for x in os.listdir(a.carpeta)
                       if x.lower().endswith(exts)), key=orden)
    if not archivos:
        print("No hay imagenes en %s" % a.carpeta)
        return 2

    print("\n%d imagenes:" % len(archivos))
    for x in archivos:
        print("   " + os.path.basename(x))

    # huecos en la secuencia
    nums = [orden(x)[0] for x in archivos if orden(x)[0] < 10 ** 9]
    if nums:
        faltan = [n for n in range(min(nums), max(nums) + 1) if n not in nums]
        if faltan:
            print("\n  !! faltan las paginas: %s" % ", ".join(str(n) for n in faltan))
            print("     corre generar.py --faltantes antes de armar el PDF")

    try:
        from PIL import Image
        tamanos = set()
        paginas = []
        roto = []
        for x in archivos:
            try:
                im = Image.open(x)
                im.load()
                im = im.convert("RGB")
            except Exception as e:
                roto.append((os.path.basename(x), e))
                continue
            tamanos.add(im.size)
            paginas.append(im)
        if roto:
            print("\n  !! %d imagen(es) ilegibles, no entran al PDF:" % len(roto))
            for n, e in roto:
                print("     %s  (%s)" % (n, e))
            print("     borralas y corre generar.py --faltantes")
            return 2
        if not paginas:
            print("\n  !! ninguna imagen se pudo leer.")
            return 2
        if len(tamanos) > 1:
            print("\n  ~ ojo: hay %d tamanos distintos %s" % (len(tamanos), sorted(tamanos)))
        paginas[0].save(a.salida, "PDF", save_all=True, append_images=paginas[1:],
                        resolution=150.0, quality=a.calidad)
    except ImportError:
        print("\n  (sin Pillow: uso el escritor interno, requiere JPEG)")
        jpgs = [x for x in archivos if x.lower().endswith((".jpg", ".jpeg"))]
        if len(jpgs) != len(archivos):
            print("  !! sin Pillow solo puedo armar el PDF con JPEG.")
            print("     volve a generar con salida .jpg o instala Pillow.")
            return 2
        pdf_desde_jpegs(jpgs, a.salida)

    mb = os.path.getsize(a.salida) / 1048576.0
    print("\n  %s  ·  %d paginas  ·  %.1f MB" % (a.salida, len(archivos), mb))
    if mb > LIMITE_MB:
        print("\n  >>> Pasa de %d MB: casi toda plataforma pide 'Link de descarga externa'."
              "\n      Bajalo con --calidad 80, o parti el PDF por capitulos." % LIMITE_MB)
    return 0


if __name__ == "__main__":
    sys.exit(main())
