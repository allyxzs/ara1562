import argparse, json, sys
from .core import analyze, chart_svg, demo_input
from .server import serve

TITLES = {"en": "Invoice Dispute Tracker", "pt": "Rastreador de Faturas em Disputa", "es": "Rastreador de Facturas en Disputa"}

def show(r, lang="en"):
    print(f"ARA 1562 — {TITLES.get(lang, TITLES['en'])} (demo, 2026-12-18)")
    for it in r["items"]:
        print(f"- {it['label']:<34} {it['tag_key']:<12} {it['value']}")
    print(r["summary"])
    for k in r["kpis"]:
        print(f"{k['label_key']}: {k['value']}")

def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("--version", "version"):
        print("ara1562 1.0.0"); return 0
    ap = argparse.ArgumentParser(prog="ara1562")
    ap.add_argument("cmd", nargs="?", default="demo", choices=["demo", "track", "grafico", "serve"])
    ap.add_argument("arg", nargs="?")
    ap.add_argument("--lang", default="en", choices=["en", "pt", "es"])
    args = ap.parse_args(argv)
    try:
        if args.cmd == "demo":
            show(analyze(demo_input()), args.lang)
        elif args.cmd == "track":
            if not args.arg:
                print("usage: ara1562 track exemplo/faturas.json", file=sys.stderr); return 2
            with open(args.arg, encoding="utf-8") as f:
                show(analyze(json.load(f)), args.lang)
        elif args.cmd == "grafico":
            out = args.arg or "assets/grafico.svg"
            with open(out, "w", encoding="utf-8") as f:
                f.write(chart_svg())
            print("wrote", out)
        elif args.cmd == "serve":
            serve()
    except (ValueError, KeyError, OSError) as e:
        print(f"error: {e}", file=sys.stderr); return 1
    return 0
