# -*- coding: utf-8 -*-
"""estado.py — memoria entre corridas (investigador-estado.json en la carpeta de trabajo).

  python -X utf8 estado.py ver
  python -X utf8 estado.py observar <adset_id> <YYYY-MM-DD sentencia> "<nombre>" ["nota"]
  python -X utf8 estado.py madre-bajada <campaign_id> "<nombre>"        # anota la hora de la bajada del 30 %
  python -X utf8 estado.py madre-subida <campaign_id> "<nombre>"        # anota la hora de la última subida
  python -X utf8 estado.py limpiar <id>                                  # saca un conjunto o una madre
Opcional: --estado <ruta> (default investigador-estado.json).
"""
import sys, os, json, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib_norm as L
args = sys.argv[1:]
ruta = "investigador-estado.json"
if "--estado" in args: i = args.index("--estado"); ruta = args[i + 1]; del args[i:i + 2]
E = json.load(open(ruta, encoding="utf-8")) if os.path.exists(ruta) else {"observaciones": {}, "madres": {}}
E.setdefault("observaciones", {}); E.setdefault("madres", {})
cmd = args[0] if args else "ver"
ahora = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")
if cmd == "ver":
    print(json.dumps(E, ensure_ascii=False, indent=1))
elif cmd == "observar":
    E["observaciones"][args[1]] = {"desde": ahora[:10], "sentencia": args[2], "nombre": args[3] if len(args) > 3 else "", "nota": args[4] if len(args) > 4 else ""}
elif cmd == "madre-bajada":
    E["madres"].setdefault(args[1], {})["bajada_en"] = ahora; E["madres"][args[1]]["nombre"] = args[2] if len(args) > 2 else ""
elif cmd == "madre-subida":
    E["madres"].setdefault(args[1], {})["subida_en"] = ahora; E["madres"][args[1]]["nombre"] = args[2] if len(args) > 2 else ""
elif cmd == "limpiar":
    E["observaciones"].pop(args[1], None); E["madres"].pop(args[1], None)
else: raise SystemExit(__doc__)
if cmd != "ver": L.escribir_json(ruta, E); print("ok", cmd, args[1:2], "→", ruta)
